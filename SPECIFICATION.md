# SPECIFICATION: The Knowable Past, version 1

> **Waiting on the concept.** This early draft has no standing until [CONCEPT-IDEA.md](./CONCEPT-IDEA.md) is approved. It doesn't authorize anyone to build, recruit or spend.

| Field | Value |
| --- | --- |
| Status | Draft 0.1 · waiting on concept approval |
| Concept | [CONCEPT-IDEA.md](./CONCEPT-IDEA.md), draft 0.2, not reviewed |
| Project lead | Yorke E. Rhodes III / Ethical Tech CoLab |
| Drafting assistance | Copilot in VS Code |
| Reviewer(s) | Not yet assigned |
| Last updated | 2026-12-23 |

## 1. Summary

Version 1 has two separate parts.

- **The exercise** is a paper kit built around two fictional supplier cases. People decide what to do at three dates, using only what was public by each date, and learn the outcome at the end. A small rehearsal checks that the kit works and can be scored fairly.
- **The Snapshot test** checks whether Tavily can supply dated copies of public AI policy pages for a later case. It is capped at 150 credits.

Neither part needs an app, and the exercise doesn't depend on the test.

## 2. Goals and non-goals

**Version 1 must:**

1. Let someone who didn't write the cases run a session from the kit alone.
2. Keep evidence from after each decision date hidden until the outcome is revealed.
3. Let two people working separately tell what each participant decided and why, and whether they relied on later facts.
4. If the Snapshot test goes ahead, show what Snapshot returns, how repeatable it is and what it costs.

**Version 1 won't:**

1. Prove that the method works. The rehearsal is too small for that.
2. Use real companies, workers or allegations.
3. Include an app, website, searchable archive, knowledge graph or AI agent.
4. Study students or be used for a grade.

## 3. People and permissions

| Role | Can | Can't |
| --- | --- | --- |
| Project lead | Choose reviewers, stop a case, decide what happens next | Restart a case someone else stopped |
| Case author | Write the cases, set their dates, draft the action key | Approve, facilitate or score their own cases |
| Second reviewer | Check dates and fairness, change the action key, stop a case | Score or take part |
| Facilitator | Run sessions, hand out packets, collect forms | Reveal later evidence early or suggest an answer |
| Participant | Decide, change their mind in later rounds, leave at any time | Change a form once it's collected |
| Scorer (two) | Score coded forms against the items public by each date | See the outcome, the format or the other scorer's marks before finishing |
| Tavily key holder | Make calls within the cap and keep the log | Share the key or pass the cap |

The project lead can also be the case author and key holder. Otherwise each person has one role, because knowing the ending would bias the scoring. A full rehearsal therefore needs **nine people**, or eight if the second reviewer also facilitates.

## 4. User stories

| ID | Story | Priority |
| --- | --- | --- |
| US-01 | As a participant, I want to see only what was public by each decision date, so that I judge the decision rather than the outcome. | Must |
| US-02 | As a participant, I want my earlier answers kept as I wrote them, so that I can see how my judgment changed. | Must |
| US-03 | As a facilitator, I want a script, timings and sealed packets, so that I can run a session without the author. | Must |
| US-04 | As a scorer, I want clear rules and coded forms, so that my marks don't depend on knowing the ending. | Must |
| US-05 | As a second reviewer, I want to check every date and stop a case, so that nobody uses an unfair or harmful one. | Must |
| US-06 | As the project lead, I want both formats tried on the same cases, so that I can judge whether the staged reveal is worth the extra effort. | Must |
| US-07 | As the project lead, I want to know what Snapshot returns and costs, so that I can decide whether a public-source case is practical. | Should |
| US-08 | As the Tavily account owner, I want every paid call logged against a cap, so that this project can't use up other projects' credits. | Must, if the test runs |

## 5. Functional requirements

### The exercise

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-01 | There are two fictional cases, each with three decision dates. Round 1 has five items, rounds 2 and 3 add three each, and the reveal adds three later ones. One case ends in documented harm and the other in a harmless explanation. | US-01, US-06 | Given both finished cases, when the second reviewer compares them, then the counts match and any difference in difficulty is written down. |
| FR-02 | In each case, at least two items trace back to the same original source. | US-01 | Given a finished case, when the second reviewer traces its items, then at least one repeated source is found and the debrief points it out. |
| FR-03 | Every item shows its source, its publication date and the date of the record proving it was public. Each packet also lists kinds of sources that had nothing by that date. | US-01, US-05 | Given any item, when a participant reads it, then all three details are visible or marked "unknown". |
| FR-04 | An item can appear in a round only if a dated record shows it was public on or before that round's date. | US-01, US-05 | Given a packet, when the second reviewer checks every title, date, citation, footer and file name, then none is later than the round's date. Given an item with an uncertain date, then it appears only in the debrief. |
| FR-05 | At each date, participants fill in one form with an action, the main reason, the items they relied on, another possible explanation, the missing fact that would change their answer, and their confidence from 0 to 100. The actions are: continue and monitor, commission an independent investigation, pause new orders pending verification, or begin a responsible disengagement review. | US-02, US-04 | Given a collected form, when a scorer reads it, then it has one action, and every other field has an answer, "don't know" or a recorded blank. |
| FR-06 | In the staged format, each form is collected before the next packet opens, and the outcome is revealed only after the last form is collected. | US-01, US-02 | Given a round has ended, when the next packet is opened, then no participant still has a form from an earlier round. |
| FR-07 | In the comparison format, participants get the same items and the outcome at the start, then fill in the same form for each of the three dates. | US-06 | Given one case in both formats, when their items are compared, then they are identical and only the order of release differs. |
| FR-08 | Group 1 does case A staged, then case B in the comparison format. Group 2 does case A in the comparison format, then case B staged. | US-06 | Given a finished rehearsal, when the running order is checked, then each case was used in both formats and each format went first once. |
| FR-09 | The facilitator guide has a script, timings, a running order and a debrief sheet. Each round's packet and the reveal are sealed separately. | US-03 | Given someone who didn't write the cases and has only the kit, when they run a session, then they finish it without the author's help, and any question they had is recorded. |
| FR-10 | The debrief sorts what people learned into four groups: could have been found, was found, was inferred, and still unknown. It also names gaps by language and kind of source. | US-03 | Given a finished session, when the debrief sheet is checked, then every group has an entry or "none". |

### Fair scoring

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-11 | Before the first session, the case author and second reviewer agree an action key: the weakest and strongest action the evidence supports at each date. | US-04, US-05 | Given the kit is ready, when the facilitator checks it, then both people have signed and dated the key. |
| FR-12 | Two scorers separately mark whether each form's reasoning can be followed and whether it uses a later fact. Forms show a code, not a name, group or format. | US-04 | Given all collected forms, when both scorers finish, then every form has two independent marks. |
| FR-13 | Results count later facts, warranted inquiries, false alarms and missed warnings separately for each format. | US-04, US-06 | Given the marked forms, when results are tallied, then the four counts appear side by side and aren't combined into one score. |
| FR-14 | A rehearsal note reports counts, scorer disagreements, blanks, problems and suggested changes. It is published only if the answer to OQ-06 allows it. | US-06 | Given the note, when the second reviewer reads it, then every number traces to a scoring sheet and nothing claims the method works. |

### Safety

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-15 | The project lead or second reviewer can stop a case at any time. Only the person who stopped it can restart it. | US-05 | Given a stopped case, when anyone asks for its packets, then they aren't used, and the reason and date are on record. |
| FR-16 | Every person, company, factory and address in a case is invented. | US-05 | Given a finished case, when each name is searched on the web, then no real supplier, worker or brand in that industry matches, and the search date is recorded. |
| FR-17 | Participants choose their own code, get a content notice before starting and can leave without giving a reason. No list links codes to names. | US-02 | Given all collected forms, when they are checked, then none contains a name, email address or student number. |

### The Snapshot test

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-18 | The test starts only when the project lead and account owner have agreed, the project's key shows a limit of 250 credits, and the 20 pages, 10 searches and two dates are fixed. | US-07, US-08 | Given any of these is missing, when the key holder prepares the first call, then the test doesn't start. |
| FR-19 | Every paid call is logged before the next one, and no call is made that could take the test past 150 credits. | US-08 | Given 145 credits logged and a call that could cost 8, when the key holder checks the total, then the call isn't made. |
| FR-20 | Every result is saved with its address, title, snapshot date, retrieval time and SHA-256 hash. | US-07 | Given any number in the test note, when a second reader looks it up, then they find the saved result and a matching hash. |
| FR-21 | Every search and page extract is repeated at least seven days later with the same inputs. | US-07 | Given both runs, when they are compared, then every added, missing, reordered or changed result is counted. |
| FR-22 | A test note answers four questions: what a call costs, how many of the 20 pages have a usable copy at each date, how many copies changed between dates, and how many results changed on repeat. | US-07 | Given the note, when the project lead reads it, then each answer is a count out of a total, with failures included. |
| FR-23 | The note and results stay in `private/` until Tavily agrees in writing that they can be published. | US-07, US-08 | Given there is no written agreement, when this repository is checked, then it contains no results about Snapshot's coverage or repeatability. |

## 6. Materials

| Material | What it contains | If there's nothing to show | If something goes wrong |
| --- | --- | --- | --- |
| Briefing sheet | The participant's role, the four actions, the content notice and how to leave | Not applicable | Someone thinks they know the real story: they tick a box on the form |
| Round packet, one for each date | The decision date, items with their dates, and kinds of sources with nothing found | "Nothing found" is printed, never left out | A later fact slips in: stop, record it and leave that round out of the comparison |
| Decision form, one for each date | The fields in FR-05 and a box for "I think I know how this ends" | Blank answer: ask once, then record it as blank | Two actions marked: ask the participant to choose before collecting it |
| Reveal packet | The outcome and three later items | Not applicable | Opened early: end that group's session and report it |
| Facilitator guide | Script, timings, running order and debrief sheet | Not applicable | Too few people: run a walkthrough and make no comparison |
| Scoring sheet | One row for each form: code, items public by that date, two marks, the words that show a later fact, and a note | Blank form: mark "can't score" | The scorer recognizes the format or ending: note it |
| Tavily log | One row for each paid call | No results: log a zero and any error message | Refused or overpriced call: stop and tell the account owner |

## 7. Data

| Record | Fields |
| --- | --- |
| Case | `case`, `version`, `status` (draft, checked or stopped), `status_by`, `status_date`, `status_reason`, `difficulty_notes`, `names_checked_date` |
| Round | `case`, `round`, `decision_date`, `sources_with_nothing` |
| Evidence item | `item_id`, `case`, `round`, `title`, `source_type`, `language`, `event_date`, `published_date`, `public_record_date`, `text`, `original_source` |
| Decision form | `form_id`, `participant_code`, `group`, `format`, `case`, `round`, `action`, `reason`, `items_used`, `other_explanation`, `missing_fact`, `confidence`, `knows_ending` |
| Action key | `case`, `round`, `weakest_supported`, `strongest_supported`, `agreed_by`, `agreed_date` |
| Score | `form_id`, `scorer_code`, `can_follow`, `later_fact`, `words_showing_it`, `note` |
| Debrief | `case`, `group`, `could_be_found`, `was_found`, `was_inferred`, `still_unknown`, `gaps` |
| Tavily call | The log fields in [TAVILY-CREDITS.md](./TAVILY-CREDITS.md#6-rules-for-every-paid-call); `purpose` is `price check`, `first run` or `repeat` |

Each case has three rounds, many items and one action key for each round. Each participant completes six forms, three for each case. Each form gets two scores. Scorers don't see `group` or `format`.

**Keeping and deleting:** The project lead stores paper forms and scoring sheets outside this repository, then destroys them 30 days after the rehearsal note is accepted. A participant can have their forms removed before then by giving their code. Saved Snapshot text stays in `private/` until the project ends, or sooner if Tavily requires it.

## 8. Rules

**Definitions**

- **Later fact:** a reason that relies on something not in the items public by that date, or that treats the outcome as known.
- **Order of actions,** weakest to strongest: continue, investigate, pause, begin a disengagement review.
- **Warranted inquiry:** choosing to investigate, or a stronger supported action, when the key says the evidence supports more than continuing.
- **False alarm:** choosing an action stronger than the key supports. Pausing orders or leaving can hurt workers, so false alarms are never offset against missed warnings.
- **Missed warning:** choosing an action weaker than the key supports.
- **Usable copy:** the returned text contains the policy itself, not only menus, a cookie notice or an error message.
- **Changed copy:** the policy's own text differs between the two dates, not only menus or page dates. A person confirms each one.
- **Match:** a repeated search returns the same addresses in the same order, or a repeated extract returns the same text.

**Edge cases**

- **Repeated stories:** two items from one original source count as one source.
- **Missing pages:** a page Snapshot doesn't have is a gap in Snapshot. It doesn't show the page didn't exist.
- **Known endings:** forms with that box ticked stay in the note but leave the comparison.
- **Too few people:** with fewer than four participants or two scorers, run a walkthrough and report that no comparison was made.
- **Tavily unavailable:** if the plan doesn't include Snapshot or the price breaks the cap, report that and stop. The exercise goes ahead.

**What the results would change (proposed)**

| If | Then |
| --- | --- |
| Scorers agree about later facts on fewer than 80% of forms | Rewrite the scoring rules and rehearse again |
| No more than 1 of the 12 comparison-format forms uses a later fact | Discuss stopping, because the problem may be too small to justify the project |
| Later facts leak into staged sessions | Fix the paper process first; consider software only if paper can't do it |
| At least 14 of 20 pages have usable copies at both dates, and at least 57 of the 60 repeated searches and page extracts match | Consider specifying a public-source case |
| Fewer pages or matches than that | Use another archive or stay with fictional cases |

With four participants, each format produces 12 forms: four people, three dates. That is enough to find problems with the kit, not to show an effect.

## 9. Quality requirements

| Area | Requirement |
| --- | --- |
| Time | One case, including the debrief, fits in 60 minutes, so each volunteer gives about two hours. The rehearsal measures this. |
| Reading | A round packet is no longer than two pages. |
| Plain language | After the briefing, someone new to sourcing can explain the decision in their own words. |
| Accessibility | Sheets work in black and white at 12-point type or larger, with a tagged digital copy for screen readers. |
| Privacy | No names on forms, and no participant records in this repository. |
| Security | No keys in this repository, chats or logs. |
| Cost | No software cost for the exercise. At most 150 credits for the test and 250 a month overall. |
| Versions | Every sheet in a kit shows the same version number. |

## 10. People and services needed

| Need | For | Cost | If unavailable |
| --- | --- | --- | --- |
| Nine people, or eight if the second reviewer facilitates | Full rehearsal | Their time | Run a walkthrough with no comparison |
| Tavily plan that includes Snapshot | Snapshot test | Up to 150 credits | Skip the test |
| Internet Archive | Checking dates and replacing missing copies | Free | Set the item aside |
| GitHub | Documents and reviews | Free | Use local copies |

If this is too much for January, cut the Snapshot test first, then the comparison format. Cutting the comparison would move US-06 to a later version.

## 11. Version 1 is done when

- [ ] Both cases pass the second reviewer's checks.
- [ ] Someone who didn't write the cases has run a session from the guide.
- [ ] Two scorers have marked every form, and their agreement is reported.
- [ ] The rehearsal note says what happened and what should change.
- [ ] The Snapshot test note is finished, or the reason the test didn't run is recorded.
- [ ] This repository contains no keys, participant records or raw captures.

There is no public website to deploy, because the concept rules out deployment at this stage.

## 12. Open questions

| ID | Question | Who can answer | Needed by |
| --- | --- | --- | --- |
| OQ-01 | Who is the second reviewer? | Project lead | Before the cases are written |
| OQ-02 | Can the CoLab find nine people for January? | Project lead | Before a date is set |
| OQ-03 | Who owns the Tavily account, and does its plan include Snapshot? | Project lead | Before the test |
| OQ-04 | Are the numbers in section 8 the right ones? | Project lead and second reviewer | Specification review |
| OQ-05 | Which 20 pages, 10 searches and two dates will the test use? | Project lead | Before the test |
| OQ-06 | Would publishing rehearsal results, or using the kit in a class, count as research on participants? | NYU's human-subjects review office | Before volunteers are recruited |
| OQ-07 | May the project publish results about Snapshot? | Tavily | Before publication |
| OQ-08 | Does anyone involved have ties to the companies whose pages are tested? | Everyone involved | Before the page list is fixed |

## 13. Reviewer sign-off

- [ ] The concept was approved first, and nothing here contradicts it.
- [ ] Every "Must" story has at least one requirement, and every requirement can be checked.
- [ ] The records cover everything the materials show.
- [ ] Blank answers, errors and edge cases are covered.
- [ ] The people, time and credits are realistic. If not, the reviewer says what to cut.

| Reviewer | Date | Verdict | Conditions / changes required |
| --- | --- | --- | --- |
| Unassigned | Pending | **Not reviewed** | Record the human decision here. |

Choose **approved**, **approved with changes** or **needs rework**. Approval would allow `PLAN.md` and `BACKLOG.md` to be drafted, nothing more.
