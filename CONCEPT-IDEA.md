# CONCEPT-IDEA: The Knowable Past

*What could we have known, when could we have known it, and what could we have done differently?*

**Purpose:** Decide whether this question warrants a research project, who would use it and what the first case should test. This is not a specification or approval to build.

| Field | Value |
| --- | --- |
| Status | Draft for human review · concept stage only |
| Project lead | Yorke E. Rhodes III / Ethical Tech CoLab |
| Drafting assistance | Microsoft Copilot |
| Reviewer(s) | Not yet assigned |
| Created / last updated | 2026-12-23 / 2026-12-23 |
| Proposed repository | `Ethical-Tech-CoLab/the-knowable-past` |
| Companion | [RESEARCH.md](./RESEARCH.md) · research background, sources and possible extensions |
| Method | [Ethical Tech CoLab Project Startup Guide](https://github.com/Ethical-Tech-CoLab/project-startup-guide) · [method overview](https://yorkerhodes3.github.io/portfolio/p/project-startup-guide/) · [prior CoLab concept](https://github.com/Ethical-Tech-CoLab/frontier-half-life/blob/main/CONCEPT-IDEA.md) |

## 1. One-sentence pitch

**The Knowable Past** lets students and public-interest researchers revisit a consequential decision using only evidence they could have found by a chosen date, then defend or revise their judgment as new evidence appears.

## 2. The problem

A buyer must decide whether to investigate a factory. Months later a report names the factory and documents harm. A search today puts that report first. It may also turn up a revised supplier list, a corrected article and several stories that all cite one original interview. Which warning signs could the buyer actually have found before deciding?

A poor outcome does not prove a poor decision. A lack of archived warnings does not prove there was no danger. The practical problem is to tell the difference between a missed signal, a weak signal, a gap in the record and a conclusion that only looks obvious in retrospect.

**What we still need to learn:** Would seeing that distinction change how students justify a decision or how investigators prioritize verification? No interviews, classroom tests or incident investigations are represented as completed.

## 3. Who it is for

| Audience | What they need to decide | How they might encounter the work |
| --- | --- | --- |
| Primary: ethical sourcing students and instructors | Was further inquiry warranted, and what would justify a different decision? | A CoLab or NYU *Beyond the Brand* classroom exercise |
| Secondary: human rights researchers and worker advocates | Which lead warrants safe corroboration, and what is missing? | A reviewed case discussion or methods paper |
| Secondary: responsible AI researchers | Did an agent find the evidence, remember the outcome or repeat a claim? | A reproducible evaluation with a documented cutoff |
| Decision-maker: CoLab project lead and independent reviewer | Is the question useful, feasible and safe enough to advance? | Concept review; no sponsorship or institutional approval assumed |

Workers and communities could bear the cost of a false inference or unsafe disclosure. Their interests matter even when they are not using the research tool.

## 4. The idea

**Proposed first case: The Disappearing Supplier.** A factory appears on one dated supplier list and not the next. Is the difference meaningful enough to act on? Begin with a fictional classroom case so nobody has to expose a worker or accuse a real company to test the method. Treat Tavily Snapshot as a possible source, not a dependency.

**A day in the life:**

1. A student sees the decision date, what the buyer must decide and the dated sources available in that round. The outcome remains hidden.
2. The student identifies an assertion, its source, a competing explanation and the missing fact that would change the recommendation. They choose an action and record confidence before moving on.
3. A new list omits the factory. The student checks whether the lists have the same scope, whether a name changed and whether two reports really represent two sources. They may keep or revise the recommendation without overwriting the first one.
4. After the final decision, the instructor reveals later evidence. The group distinguishes what was discoverable, what the student found, what the student inferred and what remains unknown. Credit goes to defensible reasoning, not guessing the ending.

**Testable proposition:** Compared with a conventional retrospective case discussion, staged disclosure will reduce the use of later facts to justify earlier decisions without discouraging justified escalation. If a paper exercise does this just as well, keep it on paper. If the record is too sparse, publish the limitation rather than a verdict.

The broader research agenda includes AI disclosure changes, remedy verification, evidence genealogy and human versus AI decision replay. These share a method, not a commitment to build four products.

## 5. What success looks like

Proposed review targets, not measured outcomes or promised dates.

| Signal | How to measure it | Draft target | By when |
| --- | --- | --- | --- |
| Evidence can be checked | A second reader traces every consequential assertion to a dated source or an explicitly marked inference with supporting records. | 100% traceable; unknowns stay unknown | Before any case is used |
| Time boundaries hold | Inspect every round, including titles, metadata and citations, against the cutoff and a withheld later source. | Zero later items visible before release; same eligible item IDs on replay | Before pilot |
| Judgment is inspectable | Reviewers independently reconstruct the action, rationale, uncertainty and evidence that would change it. | Two reviewers can reconstruct each round without seeing the outcome | First dry run |
| The method helps | Compare outcome-contaminated rationales and warranted inquiries across matched cases, using a rubric set in advance. | Fewer hindsight errors with no fall in warranted inquiries; report counts and inconclusive results | First approved comparative study |

These targets test the method, not the prevalence of abuse. A small dry run cannot establish effectiveness.

## 6. Explicitly out of scope (initial release)

- No real-person profiling, live investigations, public allegations, automatic supplier sanctions or claims about a party’s actual knowledge.
- No inference that a missing webpage proves concealment, that an omitted supplier was dropped or that a public promise establishes remedy.
- No claims to replay the entire web, reproduce a person’s search history or remove knowledge from a trained model.
- No platform build, paid API commitment, public dataset or deployment at this stage.

## 7. Constraints and realities

- **Time and money:** Favor a self-contained, no-cost paper rehearsal first. Schedule, staffing and spending remain open. No vendor access is assumed.
- **Evidence:** Preserve the source version, evidence of availability, capture date, cutoff and uncertainty separately. Record gaps by language and source type. If timing is uncertain, set the item aside for the debrief. See [research §§1, 8 and 9](./RESEARCH.md).
- **Skills:** A domain reviewer should challenge the sourcing inference. A second reader should test chronology, ambiguous matches and alternative explanations. An AI system cannot approve its own work.
- **Care and permissions:** Keep sensitive material and credentials out of Git. Before any real case or participant study, establish data rights, safety review, applicable institutional review and a correction process. Do not equate public access with permission to republish.

## 8. Alternatives considered

| Option | When it is preferable or what it misses |
| --- | --- |
| Keep the existing case discussion | Lowest cost. Use as the baseline; it may already teach the lesson. |
| Give students sealed paper evidence packets | Preferred first test. It isolates the value of the reveal before investing in search or software. |
| Begin with a public AI policy change | Better if supplier documentation is unsafe or incomplete. It tests disclosure drift without identifying workers. |
| Start with a searchable historical graph | Useful only if people need to follow relationships beyond the packet. Its apparent precision can hide archive gaps. |
| Use a live search with a date filter | Useful as a comparison, not as the historical record: the page and its prominence may have changed. |

## 9. Open questions

- [ ] **Q1 · Audience:** Is the first decision a teaching problem for students or a verification problem for investigators? Proposed: students first.
- [ ] **Q2 · Case:** Should the first exercise use the fictional supplier case or dated AI policy changes? Proposed: the supplier case, with AI policy as the first public-source alternative.
- [ ] **Q3 · Evidence:** What minimum evidence of availability is sufficient? Who resolves ambiguous dates and disputed facility identities?
- [ ] **Q4 · Evaluation:** Who will mark the cases without seeing outcomes? What counts as a warranted inquiry, and how should a harmful false alarm be recorded?
- [ ] **Q5 · Safeguards:** Who can veto a case or request a correction? Which permissions are required before involving students in research or using real records?
- [ ] **Q6 · Form:** What result would justify moving beyond paper? Can the first study proceed if no commercial archive is available?

## 10. Human review and sign-off

**Decision requested:** Is this problem worth specifying, for this audience, with these boundaries? Review the concept in the project lead’s own words before advancing. The research companion is background, not a second approval.

- [ ] A human reviewer can restate the intended user, decision and benefit without naming a technology.
- [ ] The proposed first case, independent comparison, evidence rules and reasons to stop are clear.
- [ ] The reviewer has challenged harm risks, missing perspectives, success measures and alternatives.
- [ ] Blocking questions have answers or an explicit decision to defer them, with an owner.

| Reviewer | Date | Verdict | Conditions / changes required |
| --- | --- | --- | --- |
| Unassigned | Pending | **Not reviewed** | Record the human decision here. |

Choose **approve for specification**, **revise**, or **stop**. Approval here would authorize drafting `SPECIFICATION.md` only. Follow with separately reviewed `PLAN.md` and `BACKLOG.md` before building. Do not infer consent for research participation, publication or vendor use from a document approval.
