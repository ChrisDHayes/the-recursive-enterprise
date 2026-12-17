#!/usr/bin/env python3
"""Static publication sanity checks. No external sources or browser interaction tested."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from collections import Counter
from xml.etree import ElementTree
import hashlib, json, re, shutil, struct, subprocess, tempfile, zipfile, sys
ROOT = Path(__file__).resolve().parents[1]
PAGES = ['index.html', 'living-intelligence.html', 'framework-atlas.html']

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.scripts = [], [], []
        self.in_script = False
        self.script = []
        self.missing_alt = 0
        self.main_count = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag == 'main': self.main_count += 1
        if tag == 'img' and 'alt' not in a: self.missing_alt += 1
        if tag in ('a', 'img', 'link', 'script'):
            value = a.get('href') or a.get('src')
            if value: self.links.append(value)
        if tag == 'script' and not a.get('src') and a.get('type', '').lower() in ('', 'text/javascript', 'application/javascript', 'module'):
            self.in_script = True
            self.script = []
    def handle_data(self, data):
        if self.in_script: self.script.append(data)
    def handle_endtag(self, tag):
        if tag == 'script' and self.in_script:
            self.scripts.append(''.join(self.script))
            self.in_script = False

def local_target(src, href):
    parsed = urlsplit(href.strip())
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    return (src.parent / unquote(parsed.path)).resolve()

def main():
    report = {'scope': 'Static files only; no external links, empirical claims, or live-browser behavior validated.',
              'html': {}, 'markdown': {}, 'framework_assets': {}, 'documents': {},
              'checks': {}, 'blocking_issues': [], 'runtime_anchor_review': []}
    issues = report['blocking_issues']
    node = shutil.which('node')
    for filename in PAGES:
        p = ROOT/filename
        page = Page(); page.feed(p.read_text(encoding='utf-8'))
        dupes = sorted(k for k,v in Counter(page.ids).items() if v > 1)
        missing_local = sorted(set(href for href in page.links if (t:=local_target(p,href)) is not None and not t.exists()))
        unresolved = sorted(set(unquote(href[1:]) for href in page.links if href.startswith('#') and len(href)>1 and unquote(href[1:]) not in page.ids))
        js = []
        if node:
            with tempfile.TemporaryDirectory() as temp:
                for i, script in enumerate(page.scripts, 1):
                    path = Path(temp)/f'inline-{i}.js'; path.write_text(script,encoding='utf-8')
                    out = subprocess.run([node, '--check', str(path)],capture_output=True,text=True)
                    js.append({'script':i,'syntax_ok':out.returncode==0})
        report['html'][filename] = {'unique_id_count': len(set(page.ids)), 'duplicate_ids':dupes,
            'main_landmark_count':page.main_count, 'missing_img_alt_count':page.missing_alt,
            'missing_local_targets':missing_local, 'unresolved_static_fragments':unresolved,
            'inline_js_syntax':js if node else 'node not available'}
        if unresolved: report['runtime_anchor_review'].append({'file':filename,'fragments':unresolved})
        if dupes or page.main_count!=1 or page.missing_alt or missing_local or any(not x['syntax_ok'] for x in js):
            issues.append(filename+' has static structure, asset, or syntax issues')
    for p in sorted(ROOT.rglob('*.md')):
        # Markdown inline links, including linked images; not a full Markdown parser.
        hrefs = re.findall(r'\]\(([^)\s]+)\)',p.read_text(encoding='utf-8'))
        missing = sorted(set(h for h in hrefs if (t:=local_target(p,h)) is not None and not t.exists()))
        rel = str(p.relative_to(ROOT)); report['markdown'][rel]={'local_missing_targets': missing}
        if missing: issues.append(rel+' has missing relative link targets')
    for n in range(1,9):
        name=f'F{n:02}'
        svg,png=ROOT/'figures'/f'{name}.svg',ROOT/'figures'/f'{name}.png'
        try:
            root=ElementTree.parse(svg).getroot()
            title=root.find('{http://www.w3.org/2000/svg}title')
            desc=root.find('{http://www.w3.org/2000/svg}desc')
            raw=png.read_bytes()
            assert raw[:8]==b'\x89PNG\r\n\x1a\n' and raw[12:16]==b'IHDR'
            width,height=struct.unpack('>II',raw[16:24])
            assert width and height and title is not None and desc is not None
            report['framework_assets'][name]={'title':title.text,'png_dimensions':[width,height],'svg_title_desc_present':True}
        except Exception as exc:
            issues.append(name+' invalid asset: '+str(exc))
    for p in sorted((ROOT/'research').glob('*.docx')):
        try:
            with zipfile.ZipFile(p) as z:
                assert z.testzip() is None
                ElementTree.fromstring(z.read('word/document.xml'))
            report['documents'][p.name]={'zip_crc_ok':True,'main_xml_parsed':True}
        except Exception as exc: issues.append(p.name+' invalid document: '+str(exc))
    report['checks']['reference_register_numbered_items']=len(re.findall(r'^\d+\. ',(ROOT/'research/references.md').read_text(),re.M))
    report['checks']['candidate_citation_metadata_present']=(ROOT/'CITATION.cff').is_file()
    if not report['checks']['candidate_citation_metadata_present']: issues.append('missing CITATION.cff')
    # These are static scans, not a confidentiality certification.
    flagged=[]
    for p in ROOT.rglob('*'):
        if p.is_file() and p.suffix in ('.md','.html','.svg','.cff'):
            if re.search(r'\bHarbourfront\b',p.read_text(encoding='utf-8',errors='ignore'),re.I):
                flagged.append(str(p.relative_to(ROOT)))
        elif p.is_file() and p.suffix=='.docx':
            with zipfile.ZipFile(p) as z:
                if any(b'harbourfront' in z.read(n).lower() for n in z.namelist() if n.startswith('word/') and n.endswith('.xml')):
                    flagged.append(str(p.relative_to(ROOT)))
    report['checks']['employer_name_text_scan_matches']=flagged
    if flagged: issues.append('Employer name requires manual confidentiality review')
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 1 if issues else 0

if __name__=='__main__':
    sys.exit(main())
