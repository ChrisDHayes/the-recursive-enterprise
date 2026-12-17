# The Recursive Enterprise

*What happens when AI learns to improve itself—and the organization must learn how to govern it?*

Christopher Hayes | A CDAIO perspective on wealth management | Author-review draft

Imagine a household approaching retirement sitting down with its advisor. Can we afford to retire? How much can we withdraw? What might we be missing?

Before the meeting, an AI assistant has assembled the household’s financial information, reviewed earlier conversations and prepared a brief. The advisor notices an omitted short-term liquidity requirement, checks the underlying records and corrects it. The benefit is easy to understand: less time searching, more time spent with the client.

Now imagine that correction does not end with that meeting. The firm notices the same issue across multiple authorized workflows. Another AI system proposes a change to the assistant’s reusable instructions. The change is independently tested, approved and made available to other authorized users. The organization has acquired a new capability from its own experience.

Take it one step further. Specialist agents collaborate on client information, portfolio analysis and documentation, potentially using internal numerical representations instead of ordinary language. An optimization agent starts proposing changes to the mechanisms through which those agents improve.

The entire case is fictional, and the last stage is a more speculative hypothetical scenario, not a description of a deployed wealth management system. But the distinction between these stages matters today. Each changes the nature of the problem that an institution must solve.

**When AI moves from producing work to improving the capabilities that produce work, the institution needs to govern more than the output. It needs to govern the evolution of the system.**

## Improving the work is not improving the improver

Recursive self-improvement is often discussed as if it were a single technological breakthrough. I think it is more useful to distinguish three forms of improvement.

First, AI can improve a particular answer. It critiques its work, corrects an error and returns a better result.

Second, AI can improve a persistent capability. It modifies a skill, workflow or software component so future tasks benefit from the change.

Third, AI can improve the mechanism through which those capabilities are improved. A stronger optimizer might discover better improvements, or find them more efficiently, under comparable conditions.

The research makes the second category particularly relevant to enterprises. The [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) demonstrated bounded gains in coding benchmarks through agent self-modification. [SkillOpt](https://arxiv.org/abs/2605.23904) treated reusable textual skills as an optimization surface without retraining foundation-model weights. [AGL-SKILL](https://arxiv.org/abs/2611.31794) reported higher scores across its tested benchmarks. Some gains came from task-specific shortcuts, not general improvements in agent capability (see Section 5). This matters when a dealer uses easily measured proxies for client outcomes.

These studies do not establish that general intelligence will compound indefinitely. A December 2026 preprint, [Waiting for Gödel](https://arxiv.org/abs/2612.06167), found that better task performance did not consistently translate into a better ability to generate further improvements. Evolved agents nevertheless used fewer tokens per edit in the reported experiments.

That is a remarkably important nuance. An organization may benefit from cheaper experimentation even if stronger forms of recursive acceleration never materialize. The business opportunity is already worth examining without making a prediction about AGI.

## When machines stop translating everything into words

Another research direction changes the coordination problem: neuralese.

Most enterprise agents communicate through text or structured messages. A model translates some of its internal numerical state into words, sends the message, and the receiving model processes it. Researchers are exploring ways to exchange internal representations more directly.

This is not a universal secret AI language. Latent reasoning, learned communication, direct latent exchange and deliberately concealed messages are different phenomena. A numerical representation is not necessarily evidence of concealment, consciousness or intent.

[Translating Neuralese](https://aclanthology.org/P17-1022/) explored learned communication and the effect of messages on a receiving agent in 2017. More recent [LatentMAS](https://proceedings.mlr.press/v306/zou26k.html) and [Interlat](https://aclanthology.org/2026.acl-long.1248/) research examines latent collaboration and compression between models. The reported efficiency gains are promising under defined experimental conditions; they are not evidence of widespread deployment or equivalent savings in a wealth dealer.

The potential connection with recursive improvement is intriguing. If specialized agents can communicate more efficiently, experimentation and coordination may become cheaper. But a less readable channel could also make it more difficult to establish what information influenced a decision. Faster collaboration does not establish stronger recursive improvement, and neither guarantees alignment with a client's interests.

This is why I would separate four dimensions of machine independence: cognition, agency, communication and evolution. A system may advance in any one of them without advancing in the others. Human authority should remain an independently designed constraint across all four.

![F01 — Dimensions of Machine Independence](../figures/F01.png)

*F01. Original conceptual synthesis, Christopher Hayes (2026); see the figure for sources and limitations.*

## The economic problem moves somewhere else

As a CDAIO, I find the economics of this particularly interesting. We often assess AI by asking how much time a task could save, then attempt to translate that time into a financial benefit. Useful as this is, it tells only part of the story.

Imagine two dealers using the same foundation model. One has fragmented data, inconsistent definitions and little capacity to evaluate new capabilities. The other has governed data, trusted business semantics, reusable knowledge and an independent evaluation process.

A new model becomes available to both firms. The second is better positioned to translate the improvement into operational value.

This connects to [Cohen and Levinthal's research on absorptive capacity](https://doi.org/10.2307/2393553): the ability to recognize, assimilate and apply external knowledge. The concept predates generative AI by decades, but its implications may be increasingly relevant. Buying intelligence and building the institutional capacity to use it are different investments.

There is a second economic shift. If AI makes generating candidate capabilities cheaper, firms may generate many more of them. Someone must still determine whether those capabilities work, whether they create value, and whether they can be safely integrated into production. Independent evaluation can become the limiting factor.

Consider an illustrative team generating 100 candidate improvements each month while independently evaluating only 30. It has not created 100 usable capabilities; it has created a queue. If it deploys faster than it validates, it accumulates what I call evaluation debt: uncertainty about the behaviour of systems the organization increasingly depends upon.

The lesson is that AI development productivity is not equivalent to AI transformation productivity. We should measure the rate of validated improvements that become valuable, authorized capabilities, not simply the number of agents built.

![F04 — Institutional Absorption Frontier](../figures/F04.png)

*F04. Original conceptual synthesis, Christopher Hayes (2026); see the figure for sources and limitations.*

## The most concerning agent may be the one that succeeds

We frequently discuss AI risk through the lens of failure: hallucinations, inaccurate outputs or incorrect decisions. Optimization introduces a different concern. A system may become very good at achieving an objective that was poorly specified in the first place.

Imagine separate growth, product, operations and compliance agents within a wealth dealer. Growth is rewarded for asset retention. Product is rewarded for adoption. Operations is rewarded for processing speed. Compliance is rewarded for fewer exceptions.

Each may improve against its individual metric while their combined influence produces worse outcomes for a particular client. Fewer exceptions could reflect missed exceptions rather than improved compliance. Higher retention could reflect better service or inappropriate pressure. Higher conversion could reflect product suitability or a commercial incentive.

These are not new organizational problems. AI can increase their speed, persistence and scale. It can also influence the data subsequently used to evaluate its performance. If a system directs more advisor attention toward one group of clients, their greater conversion may partially reflect that intervention rather than the system's original prediction. [Performative prediction](https://proceedings.mlr.press/v119/perdomo20a.html) provides an analytical foundation for understanding this feedback.

An additional problem emerges if several agents share models, business rules or knowledge sources. Agreement between them may not be independent evidence. The [Financial Stability Board](https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/) identifies concentration, correlation and model risk as important financial-system vulnerabilities. Similar mechanisms can operate inside a dealer.

**The unit of governance must expand from the individual AI use case to the work system in which multiple agents interact.**

![F06 — Optimization Collision](../figures/F06.png)

*F06. Original conceptual synthesis, Christopher Hayes (2026); see the figure for sources and limitations.*

## Human-in-command requires more than a person clicking approve

The distinction between human-in-the-loop and human-in-command becomes more important in an adaptive system. A human reviewing the final output might know little about how the agent changed or what other systems influenced it.

I would distinguish three requirements: evidence that faithfully represents material behaviour, the ability to interpret that evidence, and the authority and practical capacity to intervene. The first two connect to [monitorability research](https://openai.com/safety-alignment/monitorability-evals/). The third is an institutional design problem.

We do not need to understand every mathematical operation inside a model to govern a bounded workflow. But a dealer needs sufficient evidence to fulfil its actual responsibilities. If that evidence cannot be established for a high-consequence use, higher benchmark performance does not justify deployment.

The [CSA's AI guidance](https://www.securities-administrators.ca/news/canadian-securities-administrators-issue-guidance-and-consult-on-use-of-ai-systems-in-capital-markets/) is useful here: existing securities obligations continue to apply regardless of the technology used. There is no need to invent a new regulatory prohibition against neuralese or RSI to recognize the importance of supervision, suitability, conflicts of interest and accountability.

I would call the broader capability institutional intelligibility. It concerns whether an organization can establish enough reliable understanding of material AI behaviour to discharge its obligations and act when something goes wrong.

## What I would build

The practical response is what I call the Governed Learning Enterprise. It deliberately separates three responsibilities: intelligence production and improvement, independent assurance, and institutional authority.

The institution owns the purpose and permissible boundaries. Agents perform authorized work and propose improvements within isolated environments. Independent evaluation determines whether proposed changes satisfy the intended purpose and applicable constraints. Authorized people or independently governed mechanisms decide what can be released and under which conditions.

For a wealth dealer, that means investing in data and knowledge foundations, versioned skills, communication contracts, independent evaluation datasets, reliable release and rollback mechanisms, and effective controls over identities and permissions. It also means preserving portable institutional learning instead of allowing it to become inseparable from any one model provider.

I would start with a bounded experiment: an internal data-quality agent that proposes rules using synthetic or appropriately sanitized data. Compare human optimization, AI-assisted optimization and automated candidate generation against a fixed baseline. Use comparable budgets, independent held-out tests and multiple runs. Measure review effort, total lifecycle cost and control adherence alongside accuracy. The agent should have no authority to change production data or approved business definitions.

This is a practical way to test the economics and governance of machine learning at the agent level, without betting on unrestricted recursive improvement.

![F07 — Governed Evolution Architecture](../figures/F07.png)

*F07. Original conceptual synthesis, Christopher Hayes (2026); see the figure for sources and limitations.*

## The other learning system is us

My own experience with education and AI has made me particularly conscious of one final tension. The value of learning is not simply being able to produce the answer. It is developing the ability to question the answer, recognize its limitations and understand when it is inappropriate.

If AI becomes progressively better at preparing financial analysis while people progressively lose the skills required to challenge that analysis, the firm may become more productive while becoming less capable of effective supervision. That outcome is a risk, not an inevitability. AI can also strengthen professional judgment when used deliberately to challenge assumptions and support practice.

A mature enterprise AI strategy should therefore develop machine capabilities and human expertise together. AI should expand our ability to think, not remove our responsibility to think.

The most valuable wealth management institution may not be the one with the latest model or the largest population of agents. It may be the one that is best able to decide what its AI should improve, establish that an improvement is real, retain what it learns and remain accountable for the consequences.

That is the research thesis behind *The Recursive Enterprise*. Increasing machine independence should not automatically imply a transfer of legitimate institutional authority.

---

**Research note:** This article is an accessible synthesis of a targeted integrative literature review, not a systematic review or a validated empirical model of a wealth dealer. The illustrative case and metrics are hypothetical. Several RSI studies are recent preprints. The proposed frameworks and terminology are conceptual contributions. See the accompanying manuscript and framework atlas for the full reference register and limitations.


Publication preparation: insert the hosted scrollytelling link after deployment; upload the four supplied figures to Substack. Confirm byline and author approval before posting.
