# The Knowable Past: Temporal Traceability and Point-in-Time Web Research

**Ethical Tech CoLab · December 23, 2026 · Research background**  
[Project concept and review gate](./CONCEPT-IDEA.md) · [Sources and evidence notes](#sources-and-evidence-notes)

*This is the originating research discussion, not a report of completed experiments. Product capabilities are documented claims, not independently tested here. Research directions, priorities and designs are proposals. The classroom scenario is fictional. Edited December 23, 2026 to correct Snapshot's availability and remove conversational references; the ideas are unchanged.*

I think the implications of **Tavily Snapshot are considerably bigger than the AI training and evaluation market it is initially targeting.** That matters for the Ethical Tech CoLab's work on traceability, human rights, responsible AI and knowledge graphs.

The most interesting opportunity is the ability to reconstruct the **information environment in which a decision was made**, rather than simply reconstructing what happened.

Those are fundamentally different research questions.

- What actually happened?
- What information was publicly available at the time?
- What could a reasonably diligent investigator have discovered?
- What did an organization claim at the time?
- How did those claims change as new information emerged?
- Could an AI agent have identified the risk before the consequences became apparent?

That last question alone could support an entire academic research program.

## 1. What is fundamentally different about Tavily Snapshot?

[Tavily Snapshot](https://www.tavily.com/snapshot), announced [December 22, 2026](https://www.tavily.com/blog/introducing-tavily-snapshot-freeze-the-web-in-time), freezes three components of the web search environment: the search index, retrieval logic and underlying page content. This allows researchers to repeat searches against a consistent historical information environment.

### From historical archives to historical intelligence

Each historical information environment can be investigated independently, without automatically incorporating subsequent web changes.

| Capability | Live search | Wayback Machine | Tavily Snapshot |
| --- | --- | --- | --- |
| Retrieve historical pages | Limited | Yes | Yes |
| Discover previously unknown historical sources | Limited | More difficult | Yes, within index |
| Freeze search ranking and retrieval | No | Not its primary purpose | Yes |
| Repeat agent investigations | Unstable | Requires engineering | Native capability |
| Historical depth | Limited | Decades | From October 24, 2026 |
| AI agent integration | Yes | Custom | Native API |

There are important practical limitations. As of December 23, 2026, [Tavily's documentation](https://docs.tavily.com/documentation/snapshot-api) offers Snapshot only on paid plans and pay-as-you-go, with standard snapshot dates beginning **October 24, 2026**. Earlier dates require contacting Tavily, and the [credits page](https://docs.tavily.com/documentation/api-credits) doesn't list a Snapshot price. The documentation also describes each snapshot as a fixed subset of the web, not a complete historical record. See [TAVILY-CREDITS.md](./TAVILY-CREDITS.md) for costs, terms and proposed limits.

For deeper historical research, I would combine it with the Internet Archive and [Common Crawl](https://commoncrawl.org/), which maintains a corpus spanning 19 years and more than 300 billion pages.

## 2. A new research discipline: Temporal Traceability

I would frame this as **Temporal Traceability: the study of how evidence, claims, relationships and knowledge evolve over time.**

Traditional supply-chain traceability follows products and materials. Temporal traceability would additionally follow the evolution of information associated with them.

### The four dimensions of traceability

- **The relationship:** what is asserted to connect.
- **The claim:** who said what.
- **The evidence:** which version supports or disputes it.
- **Discoverability:** which defined search process could find it by the cutoff.

This becomes especially powerful when combined with a temporal knowledge graph.

Instead of storing a single assertion that Company A sources from Factory B, we could store:

- When the relationship was believed to exist.
- When it was first publicly disclosed.
- When evidence of it was captured.
- When an independent source corroborated it.
- When it disappeared from public disclosures.
- Whether subsequent evidence contradicted it.
- Whether an investigator could have discovered it at a given date.

This introduces time as a first-class dimension of evidence, not merely metadata on a document.

## 3. Human rights and ethical sourcing research

This is where I see some of the greatest humanitarian potential.

### A. Forced labor and human trafficking early-warning systems

Imagine selecting a collection of subsequently documented forced labor cases and reconstructing the public information environment before each case became widely known.

#### Could the warning signs have been detected?

*Illustrative research scenario, not an actual investigation.*

The research would investigate:

- Recruitment practices and misleading employment advertisements.
- Reports from local-language media.
- Worker grievances and labor organization publications.
- Changes in corporate ownership.
- Previously disclosed supplier relationships.
- Certification changes.
- Contradictions between corporate statements and independent reporting.

The research question is not simply whether AI can identify forced labor.

**It is how much earlier AI-assisted investigation could have surfaced sufficiently credible evidence to warrant intervention.**

This could be measured in days or months, alongside false-positive rates and the cost of unnecessary investigations.

### B. Corporate identity and beneficial ownership reconstruction

This builds on earlier thinking about using corporate data providers such as Sayari and Xapien to identify networks of companies potentially associated with human trafficking.

I would combine four complementary evidence sources:

| Source | Research purpose |
| --- | --- |
| Tavily Snapshot | Historical public claims, relationships and disclosures |
| Sayari | Corporate ownership and commercial relationship research, subject to available records |
| Xapien | Investigative research and entity enrichment, subject to available coverage |
| Official registries | Independent verification of legal entities and ownership records |

A temporal graph could investigate whether changes in company names, subsidiaries, ownership or public-facing websites coincide with regulatory scrutiny or credible allegations.

A particularly interesting question would be whether a network remained economically connected after its publicly visible relationships changed.

These would be investigative leads, not proof of wrongdoing. Common ownership, shared addresses and disappearing webpages are not independently sufficient evidence of misconduct.

### C. The disappearing supplier problem

Brands change supplier lists. Factories change names. Corporate websites are redesigned. Historical relationships become difficult to reconstruct.

An academic project could examine:

- Which suppliers disappeared from published lists?
- Were there preceding labor allegations?
- Was a termination or remediation publicly documented?
- Did other brands continue disclosing the same facility?
- Did the facility reappear under a different identity?
- Did the change correspond to an actual sourcing change or merely a disclosure change?

[Open Supply Hub](https://info.opensupplyhub.org/resources/how-to-search) provides facility identifiers and contributed supplier relationships that could anchor this research. The [Business and Human Rights Centre](https://www.business-humanrights.org/en/big-issues/labour-rights/apparel-company-dashboards/) also maintains dashboards covering 275 fashion and textile companies, including historical allegations, lawsuits and supplier information.

This is an unusually practical starting point for *Beyond the Brand* students.

### D. Measuring remediation rather than promises

Most corporate accountability research can be strengthened by separating the date of a commitment from the date of independently verified action.

A temporal investigation could follow a public commitment to reimburse recruitment fees, for example, through to reported repayment and worker-confirmed outcomes.

| Stage | What the researcher measures |
| --- | --- |
| Allegation | First documented credible report |
| Acknowledgment | Time to public response |
| Commitment | Specificity and deadline of promised action |
| Implementation | Evidence that action occurred |
| Verification | Independent confirmation of outcomes |
| Persistence | Whether improvements endured |

This could produce a **Commitment-to-Remedy Index**, measuring the gap between what companies promise and what evidence demonstrates they have delivered.

## 4. Responsible AI research

There are several substantial research opportunities beyond conventional model benchmarking.

### A. AI corporate accountability and policy drift

Build a continuously updated historical record of AI developers' public commitments.

Track changes in:

- Responsible AI principles.
- Model and system cards.
- Safety evaluations and release thresholds.
- Training data disclosures.
- Copyright and consent policies.
- Privacy and data-retention policies.
- Human annotation and data-labeling labor practices.
- Environmental and energy commitments.
- Acceptable-use policies.
- Commitments to independent oversight.

The academic question becomes:

*Do AI companies strengthen, weaken, clarify or remove their commitments as commercial, technical and regulatory pressures change?*

Stanford's [Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025/index.html) already provides an excellent methodological foundation, assessing developers against 100 transparency indicators. Its [2025 edition](https://crfm.stanford.edu/fmti/December-2025/paper.pdf) highlights persistent opacity around training data, compute and downstream impacts.

I would extend that concept into a **Temporal AI Transparency Index**, measuring not just transparency at an assessment date but the durability of disclosures between assessments.

### B. Can AI agents make decisions without hindsight?

This is a particularly important research problem.

Suppose we ask an AI agent whether it would have recommended onboarding a particular supplier before that supplier became associated with a major controversy.

Today's model may already know the outcome. Even if instructed to ignore subsequent events, its internal knowledge may influence the recommendation.

Published research in the [2026 EACL *ExAnte* benchmark](https://aclanthology.org/2026.eacl-long.72.pdf) demonstrates that language models frequently violate temporal constraints despite explicit cutoff instructions.

Tavily addresses the retrieval portion of that problem, but not necessarily the model's internal knowledge.

I would design the following controlled experiment:

| Experimental group | Information access |
| --- | --- |
| A | Human investigators using historical evidence |
| B | AI using historical search only |
| C | AI using historical search with anonymized entities |
| D | Historically compatible model checkpoint and historical search |
| E | AI using today's unrestricted web |

Measure accuracy, unsupported assertions, confidence calibration, risk detection, false positives and evidence quality.

This would help distinguish genuine investigative reasoning from memorized outcomes and hindsight.

### C. AI-generated content contamination

Another fascinating area would be studying what happens to the web as AI-generated content becomes increasingly prevalent.

Researchers could examine:

- When unsupported claims first appeared.
- How subsequent publications repeated them.
- Whether apparently independent sources originated from the same material.
- How AI-generated summaries altered original claims.
- Whether repeated misinformation became more discoverable than the original evidence.
- Whether a claim gained apparent credibility through circular citation.

I would call this **evidence genealogy**.

It could become an important component of responsible AI research because ten websites repeating the same assertion do not necessarily represent ten independent sources.

### D. AI supply-chain traceability

Consider applying physical supply-chain experience to the AI ecosystem itself.

#### Tracing the AI supply chain through time

This opens up research into the human rights implications of AI development itself: the people labeling data, working in mineral extraction, assembling hardware, moderating content and living near infrastructure.

The underlying question is whether the industry's public representation of its supply chain corresponds to independently observable evidence over time.

## 5. Other academic research fields that would benefit

The opportunity extends well beyond human rights.

| Academic discipline | Potential research question |
| --- | --- |
| Economics | Could economic downturns have been detected earlier from public signals? |
| Finance | Which investment theses worked without look-ahead bias? |
| International relations | What diplomatic and commercial signals preceded a geopolitical crisis? |
| Public health | When did credible early warnings become discoverable relative to official responses? |
| Climate science and policy | How have corporate climate commitments changed relative to reported emissions? |
| Journalism | How do headlines, corrections and source attributions evolve during developing stories? |
| Sociology | How do social narratives emerge, spread and disappear? |
| Law | What representations were publicly made when a transaction occurred? |
| Business strategy | Which early signals distinguished successful emerging technologies from hype? |
| Digital humanities | How does the language surrounding a social issue evolve? |
| Labor economics | How do job descriptions, skill requirements and compensation change with AI adoption? |
| Science of science | Could emerging scientific breakthroughs have been identified before widespread recognition? |
| Environmental justice | When did communities first report harms relative to corporate or government acknowledgment? |

There is already meaningful academic precedent. The [CompuCrawl research published in *Organizational Research Methods*](https://pure.eur.nl/files/172663998/The_Internet_Never_Forgets.pdf) constructed a historical corpus of approximately 1.6 million webpages covering 11,277 North American firms between 1996 and 2020, demonstrating the value of longitudinal website research.

The opportunity now is to make that sort of investigation more accessible, interactive and repeatable using AI agents.

## 6. Three particularly interesting ideas for existing CoLab research

### Frontier Half-Life: backtesting AI market assumptions

For the CoLab's [Ethical-Tech-CoLab/frontier-half-life](https://github.com/Ethical-Tech-CoLab/frontier-half-life) research, this could become a significant methodological advantage.

At successive historical cutoffs, reconstruct the available information about:

- Frontier model performance.
- Open-weight model performance.
- Inference pricing.
- GPU availability.
- Neocloud infrastructure commitments.
- Energy demand projections.
- Capital investment announcements.

Then test whether the six-month open-model equivalency hypothesis would have been supported by evidence available at each cutoff.

Rather than fitting a compelling narrative to known outcomes, the project could evaluate the predictive performance of the thesis over time.

### Reverse stress testing for supply-chain resilience

Start with a known disruption and work backwards.

What combination of publicly observable conditions existed before the disruption?

Could those conditions have been identified through conventional monitoring? Would a knowledge graph have exposed hidden dependencies? Would an AI agent have recognized a combination of otherwise innocuous signals?

This would provide a means of testing reverse stress-testing methodologies against historical evidence rather than relying exclusively on hypothetical scenarios.

### Historical digital twins

Digital-twin thinking could extend beyond physical geometry.

Imagine a digital twin of an organization, supply network, city or industry that includes its historical information environment.

A researcher could move a time slider and observe how the relationships, evidence, publicly reported conditions and estimated risks evolve.

This would effectively become a **digital twin of knowledge**, with explicit uncertainty about what the underlying world actually looked like.

## 7. A potential flagship project for the NYU Ethical Tech CoLab

I would seriously consider launching a research initiative called:

**ETHICAL TECH COLAB · PROPOSED RESEARCH INITIATIVE**

### The Knowable Past

*What could we have known, when could we have known it, and what could we have done differently?*

| Research strand | Purpose |
| --- | --- |
| **Temporal Traceability** | Reconstruct historical evidence and relationships. |
| **Human Rights** | Identify earlier opportunities to investigate and intervene. |
| **Responsible AI** | Test reasoning, evidence quality and hindsight bias. |
| **Decision Replay** | Experience historical decisions under genuine uncertainty. |

### An interactive student experience

I would make this an experiential learning environment rather than simply a research database.

Students would be placed in a historical decision-making scenario with progressively revealed evidence.

Here is a simplified illustration of how that could work.

#### Decision Replay Lab

*Fictional scenario*

You are responsible for ethical sourcing at a global apparel brand.

**Supplier onboarding · January · New evidence**

- A supplier publishes a current audit certificate.
- The brand lists the factory as an approved supplier.

*No independently verified labor violations are available in the evidence supplied.*

**What would you recommend?**

- [ ] Continue sourcing and monitor
- [ ] Commission an independent investigation
- [ ] Pause new orders pending verification
- [ ] Begin a responsible disengagement review

*Record decision and advance.*

In the full application, students would have access to actual time-constrained web search, graph exploration, competing AI agents and evidence-validation tools.

They would make decisions before advancing the clock.

This connects directly with CoLab work on teaching uncertainty, simulation and structured debate. Students would experience the difference between making a defensible decision and simply knowing the right answer afterwards.

## 8. Proposed technical architecture

I would avoid building this as a Tavily-dependent application. Instead, build a provider-independent temporal evidence platform.

### Temporal Evidence Intelligence Platform

The most important design decision would be implementing a bitemporal knowledge graph.

At a minimum, every assertion should distinguish:

| Time dimension | Meaning |
| --- | --- |
| Event time | When something reportedly happened |
| Publication time | When a source published the information |
| Capture time | When the page was archived |
| Discovery time | When the researcher or agent found it |
| Valid time | When the asserted relationship applied |
| System time | When the graph recorded or revised the assertion |

This would allow the platform to distinguish a fact discovered today about an event five years ago from a fact that was actually discoverable five years ago.

That distinction is critical to defensible research.

## 9. Research integrity and ethical considerations

There are some substantial limitations that should become part of the research methodology itself.

- **Absence of evidence is not evidence of absence.** A missing page might reflect incomplete indexing, technical restrictions or deletion.
- **Public availability is not actual knowledge.** Discoverability does not establish that an organization knew something.
- **Historical claims are not historical truth.** An archived assertion may have been inaccurate when originally published.
- **Frozen retrieval does not freeze model knowledge.** AI models can retain information about subsequent events.
- **Coverage is unequal.** Smaller businesses, local-language publications and vulnerable communities may be systematically underrepresented.
- **Preservation can create harm.** Previously removed information may expose workers, survivors, witnesses or activists to renewed risks.
- **Cryptographic hashes establish integrity, not truth.** Evidence preservation requires documented provenance and appropriate chain-of-custody controls.

I would explicitly adopt the principles of the [Berkeley Protocol on Digital Open Source Investigations](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source), developed jointly by the UN Human Rights Office and UC Berkeley, as a methodological foundation for human rights investigations.

## 10. Where I would start

My prioritization for the Ethical Tech CoLab would be:

| Research initiative | Potential impact | Initial feasibility |
| --- | --- | --- |
| Temporal AI Transparency Index | Very high | High |
| Disappearing Supplier Project | Very high | High |
| Historical Decision Replay Lab | Very high | High |
| Evidence Genealogy | Very high | Medium |
| Forced Labor Early Warning | Exceptional | Medium |
| Frontier Half-Life Backtesting | High | Medium |
| Corporate Ownership Reconstruction | Very high | Medium |
| Historical Knowledge Digital Twins | Exceptional | Longer term |

I would start collecting dated evidence immediately, even before obtaining historical access from Tavily. The longitudinal dataset will become more valuable with every passing month.

I would also approach Tavily about an academic research partnership, specifically requesting historical coverage, research credits, snapshot provenance, multilingual coverage information, preservation rights and reproducibility guarantees.

---

**My bigger thesis is that we have spent decades building systems to trace the movement of goods, money and increasingly data. We have invested considerably less in tracing the movement and evolution of knowledge itself.**

That is the opportunity I see here.

The most consequential contribution of point-in-time web search may not be making AI better at answering historical questions. It may be giving researchers the ability to distinguish between preventable failures, genuinely unforeseeable events, inadequate investigation and decisions that were entirely reasonable given the evidence available at the time.

That would be a compelling research mission for the Ethical Tech CoLab.

## Sources and evidence notes

*Repository notes added to the original discussion. These qualify the research ideas above; they do not represent results from a CoLab study.*

| Source | What it supports | What it does not establish |
| --- | --- | --- |
| Tavily, [Snapshot documentation](https://docs.tavily.com/documentation/snapshot-api) and [launch report](https://www.tavily.com/blog/introducing-tavily-snapshot-freeze-the-web-in-time), December 2026 | Search and Extract over saved content on or before a cutoff. Tavily reports identical URL sets and 99.6% identical rankings and snippets when it repeated 283 queries about two days later. | Perfect reproducibility, repeatability over weeks or months, full coverage, actual historical search behavior or the exact time each source first became public. Save the returned evidence, not just the request. |
| Common Crawl, [CDXJ capture index](https://commoncrawl.org/cdxj-index) and [access guide](https://commoncrawl.org/get-started) | Capture timestamps, digests and locations of archived records. | A historical search ranking, comprehensive coverage or unrestricted rights to republish third-party material. |
| Haans and Mertens, [The Internet Never Forgets](https://doi.org/10.1177/10944281241284941), *Organizational Research Methods*, 2026; Garg et al., [Longitudinal Sampling of URLs From the Wayback Machine](https://arxiv.org/abs/2507.14752), 2025 preprint | Prior work on longitudinal organizational websites, archive sampling and overrepresentation of popular domains. | Representativeness of any proposed case set. Audit coverage before comparing cohorts. |
| [Open Supply Hub search guide](https://info.opensupplyhub.org/resources/how-to-search) and [Business and Human Rights Centre apparel dashboards](https://www.business-humanrights.org/en/big-issues/labour-rights/apparel-company-dashboards/) | Facility and contributor matches, allegations, responses and leads for follow-up. | Proof of a particular purchase, a continuing relationship, a violation or completed remedy. Distinguish contributor uploads from public lists compiled by others. |
| [2025 Foundation Model Transparency Index](https://crfm.stanford.edu/fmti/December-2025/paper.pdf) and [2024 methodology](https://crfm.stanford.edu/fmti/May-2024/paper.pdf) | Precedent for assessing transparency and documenting methodology changes. | Direct comparability of all annual scores. For longitudinal work, hold indicators and disclosure channels constant or explain the change. |
| Liu et al., [ExAnte](https://aclanthology.org/2026.eacl-long.72.pdf), EACL 2026; Tao et al., [ForecastGym](https://arxiv.org/pdf/2611.23045), 2026 preprint | Distinct risks from model memory and retrospective retrieval. | Proof that masking names removes hindsight or that one agent will outperform human investigators. |
| OHCHR and UC Berkeley, [Berkeley Protocol on Digital Open Source Investigations](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source), 2022 | Standards for professional, ethical collection, analysis, preservation and protection of people. | Project clearance, permission to publish sensitive records or legal admissibility of a specific item. |

### Interpreting the proposed method

The six timestamps in §8 describe different parts of the history behind the four dimensions in §2. Valid time and system time form the two axes of the bitemporal record; publication, capture, discovery and event times document the evidence behind it.

For example, suppose a February report describes an incident in January. In a January replay, the report is excluded even if the incident occurred then. A contemporaneous archived January notice found by researchers in March may be eligible for a reconstructed January evidence set, but the March discovery must not be presented as a January decision-maker’s actual knowledge. A first observed capture is not necessarily the first publication.

For any future study, distinguish a **fixed packet** experiment (everyone reads the same items) from a **fixed search environment** experiment (everyone can search the same index but may find different items). The first tests interpretation; the second also tests discovery. Use controls without a subsequent documented incident, keep unresolved cases separate from verified negatives, and record a missed warning alongside false alarms. Where a later finding is the reference point, report lead time to that finding, not days of harm prevented.

The priority table in §10 reflects judgment, not measured feasibility. No commercial relationship, data license, academic partnership, model access, or right to publish is presumed. For the proposed first exercise, the [concept document](./CONCEPT-IDEA.md) limits the scope to a fictional case pending human review.
