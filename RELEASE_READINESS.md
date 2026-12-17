# Publication readiness — S08 repository preparation

**Status: V1.0 RC2 research preview candidate; author authorized public preview on December 16, 2026.** Repository visibility is public and GitHub reported successful Pages deployment on December 17, 2026. Sampled hosted desktop browser checks passed on December 17; final validation and broader device and interaction testing remain open.  
December 16, 2026 · Repository preparation and preview authorization, not a new research edition.

The [original RC2 import](https://github.com/ChrisDHayes/the-recursive-enterprise/commit/5e3ee51481c8dc50fc0d2134adb7e97d6d6950d8) preserves all 41 baseline files. This stage improves the public-facing repository documentation and adds draft citation metadata. It does not modify the creative HTML engine, figures, or research manuscripts.

## 1. Release gates

| Gate | Current disposition | Evidence or next action |
| --- | --- | --- |
| RC2 preservation | Complete | Original Git commit, file hashes and tree identity verified. |
| Repository landing experience | Prepared for author review | [README](README.md): narrative lead, four illustrated entry points and links to all eight exhibits. |
| Citation metadata | Draft prepared | [CITATION.cff](CITATION.cff): title, author, candidate version and repository; no invented ORCID, DOI or release date. YAML parsed; full CFF schema validation remains open. |
| Static package QA | See S08 output | [Static validation report](research/qa-s08-static.json) and [reproducible script](scripts/validate_release.py). Review reported dynamic-anchor exceptions in a real browser. |
| Targeted evidence audit | Inherited from S07 | [Assurance register](research/assurance-s07.md): selected sources and full-text sections, not replicated experiments. |
| Complete source and APA reconciliation | Open | Independently verify each material numerical claim and caption, source versions, author/date/title/DOI and APA 7 formatting across formats. |
| Accessibility | Partial | Inherited S07 sampled Chromium skip-link, focus and reduced-motion tests. Full keyboard path, contrast, zoom/reflow, screen reader and actual assistive technology review still required. |
| Browser and devices | Partial | Earlier Chromium viewport tests passed sampled checks. A new local attempt could not launch because no executable Chromium browser was installed. Hosted desktop Chrome smoke test passed for all three experiences; sampled flagship act navigation worked, and all eight atlas images loaded. Firefox, Safari, physical mobile, and exhaustive navigation checks remain open. |
| Reader comprehension | Open | Recruit independent readers using the [protocol](research/reader-test-protocol.md); report misconceptions and unresolved friction, not just completion. |
| Author / organizational permissions | Author decision | Confirm byline, voice, rights, confidentiality, references and any organizational permissions. Do not imply an employer endorsement. |
| Licensing | Author decision | Decide reuse rights for prose, original figures and HTML/code; document scope explicitly. No license has been selected. |
| Public deployment | GitHub reports success | [Production deployment run](https://github.com/ChrisDHayes/the-recursive-enterprise/actions/runs/50079331248) reported the [hosted preview](https://chrisdhayes.github.io/the-recursive-enterprise/). The [subsequent navigation deployment](https://github.com/ChrisDHayes/the-recursive-enterprise/actions/runs/50082306088) also succeeded. The hosted HTML pages and GitHub-rendered Markdown manuscript and both articles opened in desktop Chrome. The Word link was changed to GitHub’s verified raw document URL; actual DOCX download/open and broader device testing remain open. |
| External launch | Not initiated | Author-approved final research and design articles, then coordinated Substack and LinkedIn distribution. |

## 2. Clean publication boundary

- This repository is for **independent conceptual research**, not a specific firm's internal strategy.
- Fictional case, invented lab values, and hypothetical scenarios must retain those labels.
- Distinguish bounded empirical evidence, emerging findings, official guidance and original conceptual synthesis. Do not represent proposed frameworks as validated standards.
- Preserve source versions and verification limitations.
- Do not import confidential strategy deliverables, real client data, privileged information, internal staffing, budget details or security architecture. Static name scanning is only a preliminary check.

## 3. Three decisions before a public release

| Decision | Recommended starting position |
| --- | --- |
| Attribution | Christopher Hayes; CDAIO perspective on wealth management. Confirm that credentials, affiliation wording (if any), and personal views statement reflect the author's intended byline. |
| Reuse | Defer licensing until the author confirms rights. Consider separately defining reuse for essay/framework artwork versus website code, or retain a single rights-controlled publication. |
| Visibility | Author authorized RC2 public preview; public repository visibility verified. Retain explicit limitations and distinguish preview from final release. |

The draft citation file is metadata, not a license or publication claim.

## 4. Deployment checklist — public preview, then final release

1. Document remaining gates prominently in the public preview. Complete them before designating a fully validated final release; preserve RC2 history.
2. Confirm rights and choose reuse license(s) if applicable; none has been selected. Set visibility deliberately.
3. In GitHub repository Settings → Pages, select the approved branch and repository root for static hosting, if supported by the account and repository settings. Retain `.nojekyll`. No build process is necessary.
4. Record the actual deployed URL only after the deployment succeeds. Verify all HTML experiences, links and downloads: seven acts, 28 beats (forward and backward), still mode, inspector, all eight exhibits, six lab tabs and controls, four strategy scenarios, reflection prompts, companion and atlas. Check keyboard-only use, actual mobile, Safari/Firefox/Chromium, reduced motion and external citation links.
5. Update the README and candidate citation metadata with the final version and real release date/URL. Preserve the reviewed source register and accurately report test scope.
6. Insert the verified hosted link and appropriate supplied visuals into the research and design Substack drafts; remove author-review notes only after approval. Publish research first, followed by the design companion; announce on LinkedIn.

## 5. Verification

From a local repository checkout:

```bash
python3 scripts/validate_release.py
sha256sum -c SHA256SUMS.txt
```

The script performs static file, asset, HTML and local link checks. If Node is available, it additionally parses inline JavaScript syntax. It does not replace a browser test, source audit, reader study, screening for all confidential information, or legal review. The checksum manifest describes the current repository candidate; the original RC2 manifest is preserved in its original commit.
