# CONCEPT-IDEA: The Knowable Past

*What could we have known, when could we have known it, and what could we have done differently?*

**Purpose:** Decide whether this question warrants a research project, who would use it and what the first case should test. This is not a specification or approval to build.

| Field | Value |
| --- | --- |
| Status | Approved for specification on December 23, 2026 · building is not approved |
| Project lead | Yorke E. Rhodes III / Ethical Tech CoLab |
| Drafting assistance | Microsoft Copilot |
| Reviewer(s) | Yorke E. Rhodes III, project lead · second reviewer not named yet |
| Created / last updated | 2026-12-23 / 2026-12-23 |
| Repository | [`Ethical-Tech-CoLab/knowable-past`](https://github.com/Ethical-Tech-CoLab/knowable-past) |
| Companions | [RESEARCH.md](./RESEARCH.md) · research background, sources and possible extensions<br>[TAVILY-CREDITS.md](./TAVILY-CREDITS.md) · proposed limits and setup for Tavily |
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

**Proposed first case: The Disappearing Supplier.** A factory appears on one dated supplier list and not the next. Is the difference meaningful enough to act on? Begin with a fictional classroom case so nobody has to expose a worker or accuse a real company to test the method. The exercise runs on paper and needs no web search. A fair comparison needs two matched cases, because nobody can work through the same case twice with fresh eyes.

**Separate test: Tavily Snapshot.** Treat Snapshot as a possible source for later cases, not a dependency. One small test, capped at 150 credits, will check whether it returns usable dated copies of public AI policy pages. The project lead approved this test on December 23, 2026. Supplier lists are a poor fit for this test: standard snapshot dates begin on October 24, 2026, which leaves little time for a list to change. See [TAVILY-CREDITS.md](./TAVILY-CREDITS.md).

**A day in the life:**

1. A student sees the decision date, what the buyer must decide and the dated sources available in that round. The outcome remains hidden.
2. The student identifies an assertion, its source, a competing explanation and the missing fact that would change the recommendation. They choose an action and record confidence before moving on.
3. A new list omits the factory. The student checks whether the lists have the same scope, whether a name changed and whether two reports really represent two sources. They may keep or revise the recommendation without overwriting the first one.
4. After the final decision, the instructor reveals later evidence. The group distinguishes what was discoverable, what the student found, what the student inferred and what remains unknown. Credit goes to defensible reasoning, not guessing the ending.

**Testable proposition:** Compared with a conventional retrospective case discussion, staged disclosure will reduce the use of later facts to justify earlier decisions without discouraging justified escalation. If a paper exercise does this just as well, keep it on paper. If the record is too sparse, publish the limitation rather than a verdict.

The broader research agenda includes AI disclosure changes, remedy verification, evidence genealogy and human versus AI decision replay. These share a method, not a commitment to build four products.

## 5. What success looks like

Proposed review targets, not measured outcomes or promised dates. The January dates assume a first rehearsal with CoLab volunteers, not a class.

| Signal | How to measure it | Draft target | By when |
| --- | --- | --- | --- |
| Evidence can be checked | A second reader traces every consequential assertion to a dated source or an explicitly marked inference with supporting records. | 100% traceable; unknowns stay unknown | Before any case is used; proposed January 22, 2027 |
| Time boundaries hold | Inspect every round, including titles, metadata and citations, against the cutoff and a withheld later source. | Zero later items visible before release; same eligible item IDs on replay | Before the rehearsal; proposed January 22, 2027 |
| Judgment is inspectable | Reviewers independently reconstruct the action, rationale, uncertainty and evidence that would change it. | Two reviewers can reconstruct each round without seeing the outcome | First rehearsal; proposed by January 29, 2027 |
| The method helps | Compare outcome-contaminated rationales and warranted inquiries across matched cases, using a rubric set in advance. | Fewer hindsight errors with no fall in warranted inquiries; report counts and inconclusive results | First approved comparative study; no date until the rehearsal is reviewed |

These targets test the method, not the prevalence of abuse. A small rehearsal cannot establish effectiveness.

## 6. Explicitly out of scope (initial release)

- No real-person profiling, live investigations, public allegations, automatic supplier sanctions or claims about a party’s actual knowledge.
- No inference that a missing webpage proves concealment, that an omitted supplier was dropped or that a public promise establishes remedy.
- No claims to replay the entire web, reproduce a person’s search history or remove knowledge from a trained model.
- No platform build, paid API commitment, public dataset or deployment at this stage. The one exception is the capped Snapshot test in §4.

## 7. Constraints and realities

- **Time and money:** Favor a self-contained, no-cost paper rehearsal first. Schedule, staffing and spending remain open. No vendor access is assumed. The project can use up to 300 of the CoLab’s free Tavily credits a month. Initial development and testing is exempt from that limit, and pay-as-you-go stays off.
- **Evidence:** Preserve the source version, evidence of availability, capture date, cutoff and uncertainty separately. Record gaps by language and source type. If timing is uncertain, set the item aside for the debrief. See [research §§1, 8 and 9](./RESEARCH.md).
- **Skills:** A domain reviewer should challenge the sourcing inference. A second reader should test chronology, ambiguous matches and alternative explanations. An AI system cannot approve its own work.
- **Care and permissions:** Keep sensitive material and credentials out of Git. Before any real case or participant study, establish data rights, safety review, applicable institutional review and a correction process. If an instructor would study their own students, get the institutional decision before collecting class data. Do not equate public access with permission to republish.
- **Independence:** The CoLab’s website lists Tavily and Sayari among “the organisations behind the work,” and its Tavily credits are free. Any publication that relies on either company should say so.

## 8. Alternatives considered

| Option | When it is preferable or what it misses |
| --- | --- |
| Keep the existing case discussion | Lowest cost. Use as the baseline; it may already teach the lesson. |
| Give students sealed paper evidence packets | Preferred first test. It isolates the value of the reveal before investing in search or software. |
| Begin with a public AI policy change | Better if supplier documentation is unsafe or incomplete. It tests disclosure drift without identifying workers. |
| Start with a searchable historical graph | Useful only if people need to follow relationships beyond the packet. Its apparent precision can hide archive gaps. |
| Use a live search with a date filter | Useful as a comparison, not as the historical record: the page and its prominence may have changed. |

## 9. Open questions

The project lead approved the concept with these proposed answers in place, so they stand until someone changes them. A question is ticked only once it has been answered directly.

- [ ] **Q1 · Audience:** Is the first decision a teaching problem for students or a verification problem for investigators? **Proposed:** students first, starting with a rehearsal for CoLab volunteers.
- [ ] **Q2 · Case:** Should the first exercise use the fictional supplier case or dated AI policy changes? **Proposed:** the supplier case. Use AI policy pages only for the separate Snapshot test, and as the first public-source alternative.
- [ ] **Q3 · Evidence:** What minimum evidence of availability is sufficient? Who resolves ambiguous dates and disputed facility identities? **Proposed:** a dated record, such as an archive capture, showing the item was public on or before the cutoff. A date printed on the page is not enough. The second reviewer settles disputes, and anything unsettled waits for the debrief.
- [ ] **Q4 · Evaluation:** Who will mark the cases without seeing outcomes? What counts as a warranted inquiry, and how should a harmful false alarm be recorded? **Proposed:** two people who neither wrote nor ran the case. The case author and second reviewer agree in advance which actions the evidence supports in each round. Count false alarms and missed warnings separately.
- [ ] **Q5 · Safeguards:** Who can veto a case or request a correction? Which permissions are required before involving students in research or using real records? **Proposed:** either the project lead or the second reviewer can stop a case. Anyone can ask for a correction by opening an issue in this repository. The rehearsal uses invented cases and collects no names. Student research and real records wait for institutional review.
- [ ] **Q6 · Form:** What result would justify moving beyond paper? Can the first study proceed if no commercial archive is available? **Proposed:** move beyond paper only if paper cannot keep later facts out, or if searching for evidence proves essential to the lesson. The first study does not need a commercial archive.
- [ ] **Q7 · People:** Who is the second reviewer, and who owns the CoLab’s Tavily account? **Answered in part:** Yorke E. Rhodes III owns the Tavily account as CoLab lead. The second reviewer still needs a name.

## 10. Assumptions

| We assume | Risk if wrong | How we would find out |
| --- | --- | --- |
| Ordinary case discussions produce enough hindsight errors to be worth fixing. | **High.** The project would have no purpose. | Count them in the later comparison study, because the January rehearsal is too small to show this. If there are few, stop. |
| A staged reveal reduces those errors without discouraging justified inquiry. | **High.** The method would not help. | Compare the formats on matched cases. |
| Two fictional cases can be made similarly difficult. | **Medium.** The comparison would be unfair. | The second reviewer compares them before use. |
| The CoLab can find a second reviewer and three volunteers in January. | **Medium.** The rehearsal would shrink to a walkthrough. | Confirm names before setting a date. |
| Snapshot returns usable dated copies at an affordable price. | **Low.** The exercise does not depend on it. | Run the capped test. |

## 11. Human review and sign-off

**Decision requested:** Is this problem worth specifying, for this audience, with these boundaries? Review the concept in the project lead’s own words before advancing. The research companion is background, not a second approval.

A draft specification was started early at the project lead’s request. With this approval recorded, it can go to review.

- [ ] A human reviewer can restate the intended user, decision and benefit without naming a technology.
- [ ] The proposed first case, independent comparison, evidence rules and reasons to stop are clear.
- [ ] The reviewer has challenged harm risks, missing perspectives, success measures and alternatives.
- [ ] Blocking questions have answers or an explicit decision to defer them, with an owner.

| Reviewer | Date | Verdict | Conditions / changes required |
| --- | --- | --- | --- |
| Yorke E. Rhodes III, project lead | 2026-12-23 | **Approved for specification** | Use fewer people in the rehearsal. §10 now assumes five, including the project lead, instead of nine. |

The project lead gave this verdict directly and did not fill in the checklist above.

Choose **approve for specification**, **revise**, or **stop**. Approval here would authorize drafting `SPECIFICATION.md` only. Follow with separately reviewed `PLAN.md` and `BACKLOG.md` before building. Do not infer consent for research participation, publication or vendor use from a document approval.
