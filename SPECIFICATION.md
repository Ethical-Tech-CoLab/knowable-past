# SPECIFICATION: The Knowable Past, version 1

> **Ready for review.** The concept is approved, but this specification isn't. It doesn't authorize anyone to recruit or build. The Snapshot test in it was approved separately on December 23, 2026.

| Field | Value |
| --- | --- |
| Status | Draft 0.2 · ready for review |
| Concept | [CONCEPT-IDEA.md](./CONCEPT-IDEA.md), approved December 23, 2026 |
| Project lead | Yorke E. Rhodes III / Ethical Tech CoLab |
| Drafting assistance | Copilot in VS Code |
| Reviewer(s) | Not yet assigned |
| Last updated | 2026-12-23 |

## 1. Summary

Version 1 has two separate parts.

- **The exercise** is a paper kit built around two fictional supplier cases. People decide what to do at three dates, using only what was public by each date, and learn the outcome at the end. A rehearsal with five people checks that the kit works.
- **The Snapshot test** checks whether Tavily can supply dated copies of public AI policy pages for a later case. It is capped at 150 credits.

Neither part needs an app, and the exercise doesn't depend on the test.

## 2. Goals and non-goals

**Version 1 must:**

1. Let someone who didn't write the cases run a session from the kit alone.
2. Keep evidence from after each decision date hidden until the outcome is revealed.
3. Let two people working separately tell what each volunteer decided and why, and whether they relied on later items.
4. If the Snapshot test goes ahead, show what Snapshot returns, how repeatable it is and what it costs.

**Version 1 won't:**

1. Compare the staged reveal with an ordinary discussion, or show that the method works. That needs the later study in the concept, with more people.
2. Use real companies, workers or allegations in the cases.
3. Include an app, website, searchable archive, knowledge graph or AI agent.
4. Study students or be used for a grade.

Leaving out the comparison is what makes a small rehearsal possible. It also means version 1 doesn't test the project's riskiest assumption: that ordinary discussions produce enough hindsight errors to be worth fixing.

## 3. People and permissions

The rehearsal needs **five people**: the project lead, a second reviewer and three volunteers.

| Role | Can | Can't |
| --- | --- | --- |
| Project lead | Write the cases, draft the action key, make Tavily calls within the cap, stop a case | Approve the cases, run the sessions or mark forms |
| Second reviewer | Check dates and fairness, change the action key, stop a case, run the sessions | Mark forms, reveal later evidence early or suggest an answer |
| Volunteer (three) | Decide at each date, then mark the other volunteers' forms, and leave at any time | Discuss a case, see its ending or see anyone else's marks until all the marking is done |

Five is the minimum. The project lead and second reviewer know the endings, so they can't mark forms fairly. Each form then needs its writer and two other readers. The second reviewer has already seen the cases, so running the sessions tests the kit less strictly than a newcomer would.

## 4. User stories

| ID | Story | Priority |
| --- | --- | --- |
| US-01 | As a volunteer, I want to see only what was public by each decision date, so that I judge the decision rather than the outcome. | Must |
| US-02 | As a volunteer, I want my earlier answers kept as I wrote them, so that I can see how my judgment changed. | Must |
| US-03 | As the person running a session, I want a script, timings and sealed packets, so that I can run it without the author. | Must |
| US-04 | As a reader, I want clear rules and coded forms, so that my marks don't depend on who wrote a form or how the case ends. | Must |
| US-05 | As the second reviewer, I want to check every date and stop a case, so that nobody uses an unfair or harmful one. | Must |
| US-06 | As the project lead, I want a plain account of how the rehearsal went, so that I can decide whether the kit is ready for a comparison study. | Must |
| US-07 | As the project lead, I want to know what Snapshot returns and costs, so that I can decide whether a public-source case is practical. | Should |
| US-08 | As the Tavily account owner, I want every paid call logged against a cap, so that this project can't use up other projects' credits. | Must, if the test runs |

## 5. Functional requirements

### The exercise

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-01 | There are two fictional cases, each with three decision dates. Round 1 has five items, rounds 2 and 3 add three each, and the reveal adds three later ones. One case ends in documented harm and the other in a harmless explanation. | US-01 | Given both finished cases, when the second reviewer compares them, then the counts match and any difference in difficulty is written down. |
| FR-02 | In each case, at least two items trace back to the same original source. | US-01 | Given a finished case, when the second reviewer traces its items, then at least one repeated source is found and the debrief points it out. |
| FR-03 | Every item shows its source, its publication date and the date of the record proving it was public. Each packet also lists kinds of sources that had nothing by that date. | US-01, US-05 | Given any item, when a volunteer reads it, then all three details are visible or marked "unknown". |
| FR-04 | An item can appear in a round only if a dated record shows it was public on or before that round's date. | US-01, US-05 | Given a packet, when the second reviewer checks every title, date, citation, footer and file name, then none is later than the round's date. Given an item with an uncertain date, then it appears only in the debrief. |
| FR-05 | At each date, volunteers fill in one form with an action, the main reason, the items they relied on, another possible explanation, the missing fact that would change their answer, and their confidence from 0 to 100. The actions are: continue and monitor, commission an independent investigation, pause new orders pending verification, or begin a responsible disengagement review. | US-02, US-04 | Given a collected form, when a reader opens it, then it has one action, and every other field has an answer, "don't know" or a recorded blank. |
| FR-06 | Each form is collected before the next packet opens. The outcome is revealed only after every form for that case has been marked. | US-01, US-02 | Given a round has ended, when the next packet is opened, then no volunteer still has a form from an earlier round. Given the reveal is opened, then every form already has its marks. |
| FR-07 | The guide has a script, timings and a debrief sheet. Each round's packet and the reveal are sealed separately. | US-03 | Given someone who didn't write the cases and has only the kit, when they run a session, then they finish it without the author's help, and any question they had is recorded. |
| FR-08 | The debrief sorts what people learned into four groups: could have been found, was found, was inferred, and still unknown. It also names gaps by language and kind of source. | US-03 | Given a finished session, when the debrief sheet is checked, then every group has an entry or "none". |

### Fair marking

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-09 | Before the first session, the project lead and second reviewer agree an action key: the weakest and strongest action the evidence supports at each date. | US-04, US-05 | Given the kit is ready, when the action key is checked, then both people have signed and dated it. |
| FR-10 | The two volunteers who didn't write a form mark it separately. They mark whether they can follow the reasoning and whether it relies on a later item. Forms show a code, not a name. | US-04 | Given the reveal is about to open, when the marking sheets are checked, then every form has two independent marks and nobody has marked their own. |
| FR-11 | Each case's pile also has two made-up forms: one that relies on an item from a later round and one that doesn't. Readers know some forms are made up, but not which. | US-04 | Given the finished marks, when the made-up forms are checked, then the note says how many readers caught the later item and how many marked the other form wrongly. |
| FR-12 | Results count later items, warranted inquiries, false alarms and missed warnings separately, without the made-up forms. | US-04, US-06 | Given the marked forms, when results are tallied, then the four counts appear side by side and aren't combined into one score. |
| FR-13 | A rehearsal note reports counts, disagreements between readers, blanks, problems and suggested changes. It is published only if the answer to OQ-05 allows it. | US-06 | Given the note, when the second reviewer reads it, then every number traces to a marking sheet and nothing claims the method works. |

### Safety

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-14 | The project lead or second reviewer can stop a case at any time. Only the person who stopped it can restart it. | US-05 | Given a stopped case, when anyone asks for its packets, then they aren't used, and the reason and date are on record. |
| FR-15 | Every person, company, factory and address in a case is invented. | US-05 | Given a finished case, when each name is searched on the web, then no real supplier, worker or brand in that industry matches, and the search date is recorded. |
| FR-16 | Volunteers choose their own code, learn before starting what the case is about and who will read their forms, and can leave without giving a reason. No list links codes to names. | US-02 | Given all collected forms, when they are checked, then none contains a name, email address or student number. |

### The Snapshot test

| ID | Requirement | Story | Accepted when |
| --- | --- | --- | --- |
| FR-17 | The test uses this project's own key, and its 20 pages, 10 searches and two dates are fixed before the first paid call. | US-07, US-08 | Given either is missing, when someone starts the test, then it makes no paid call. Given a call has succeeded, when the inputs are changed, then the test stops. |
| FR-18 | Every paid call is logged before the next one, and no call is made that could take the test past 150 credits or past the account's free credits. | US-08 | Given 145 credits logged and a call that could cost 8, when the call is due, then it isn't made. |
| FR-19 | Every result is saved with its address, title, snapshot date, retrieval time and SHA-256 hash. | US-07 | Given any number in the test note, when a second reader looks it up, then they find the saved result and a matching hash. |
| FR-20 | Every search and page extract is repeated at least seven days later with the same inputs. | US-07 | Given both runs, when they are compared, then every added, missing, reordered or changed result is counted. |
| FR-21 | A test note answers four questions: what a call costs, how many of the 20 pages have a usable copy at each date, how many copies changed between dates, and how many results changed on repeat. | US-07 | Given the note, when the project lead reads it, then each answer is a count out of a total, with failures included. |
| FR-22 | The note and results stay in `private/` until Tavily agrees in writing that they can be published. | US-07, US-08 | Given there is no written agreement, when this repository is checked, then it contains no results about Snapshot's coverage or repeatability. |

## 6. Materials

| Material | What it contains | If there's nothing to show | If something goes wrong |
| --- | --- | --- | --- |
| Briefing sheet | The volunteer's role, the four actions, what the case is about, who reads the forms and how to leave | Not applicable | Someone thinks they know the real story: they tick a box on the form |
| Round packet, one for each date | The decision date, items with their dates, and kinds of sources with nothing found | "Nothing found" is printed, never left out | A later item slips in: stop, record it and leave that round out of the counts |
| Decision form, one for each date | The fields in FR-05 and a box for "I think I know how this ends" | Blank answer: ask once, then record it as blank | Two actions marked: ask the volunteer to choose before collecting it |
| Marking sheet | One row for each form: code, items public by that date, two marks, the words that show a later item, and a note | Blank form: mark "can't tell" | A reader recognizes the writer: note it |
| Reveal packet | The outcome and three later items | Not applicable | Opened early: end the session and report it |
| Session guide | Script, timings and debrief sheet | Not applicable | Fewer than three volunteers: run a walkthrough |
| Tavily log | One row for each paid call | No results: log a zero and any error message | Refused or overpriced call: stop and tell the project lead |

**One session covers one case and takes about 90 minutes:** 10 for the briefing, 35 for the three rounds, 20 for marking, and 25 for the reveal and debrief.

## 7. Data

| Record | Fields |
| --- | --- |
| Case | `case`, `version`, `status` (draft, checked or stopped), `status_by`, `status_date`, `status_reason`, `difficulty_notes`, `names_checked_date` |
| Round | `case`, `round`, `decision_date`, `sources_with_nothing` |
| Evidence item | `item_id`, `case`, `round`, `title`, `source_type`, `language`, `event_date`, `published_date`, `public_record_date`, `text`, `original_source` |
| Decision form | `form_id`, `volunteer_code`, `made_up`, `case`, `round`, `action`, `reason`, `items_used`, `other_explanation`, `missing_fact`, `confidence`, `knows_ending` |
| Action key | `case`, `round`, `weakest_supported`, `strongest_supported`, `agreed_by`, `agreed_date` |
| Mark | `form_id`, `reader_code`, `can_follow`, `later_item`, `words_showing_it`, `note` |
| Debrief | `case`, `could_be_found`, `was_found`, `was_inferred`, `still_unknown`, `gaps` |
| Tavily call | The log fields in [TAVILY-CREDITS.md](./TAVILY-CREDITS.md#6-rules-for-every-paid-call); `purpose` is `price check`, `first run` or `repeat` |

Each case has three rounds, many items and one action key for each round. Each volunteer fills in three forms for each case, so a case produces nine real forms and two made-up ones. Real forms get two marks each, and made-up ones get three. Only the project lead and second reviewer know which forms are made up.

**Keeping and deleting:** The project lead stores paper forms and marking sheets outside this repository, then destroys them 30 days after the rehearsal note is accepted. A volunteer can have their forms removed before then by giving their code. Saved Snapshot text stays in `private/` until the project ends, or sooner if Tavily requires it.

## 8. Rules

**Definitions**

- **Later item:** anything not public by that round's date, including the outcome.
- **Order of actions,** weakest to strongest: continue, investigate, pause, begin a disengagement review.
- **Warranted inquiry:** choosing to investigate, or a stronger supported action, when the key says the evidence supports more than continuing.
- **False alarm:** choosing an action stronger than the key supports. Pausing orders or leaving can hurt workers, so false alarms are never offset against missed warnings.
- **Missed warning:** choosing an action weaker than the key supports.
- **Usable copy:** the returned text contains the policy itself, not only menus, a cookie notice or an error message.
- **Changed copy:** the policy's own text differs between the two dates, not only menus or page dates. A person confirms each one.
- **Match:** a repeated search returns the same addresses in the same order. A repeated extract returns the same text, or finds the page missing both times.

**Edge cases**

- **Repeated stories:** two items from one original source count as one source.
- **Missing pages:** a page Snapshot doesn't have is a gap in Snapshot. It doesn't show the page didn't exist.
- **Known endings:** forms with that box ticked stay in the note but leave the counts.
- **Fewer than three volunteers:** run a walkthrough. It checks the packets, timings and forms, but not the marking, and the note says so. One volunteer is enough for this.
- **Tavily unavailable:** if the account doesn't include Snapshot or the price breaks the cap, report that and stop. The exercise goes ahead.

**What the results would change (proposed)**

| If | Then |
| --- | --- |
| A later item reaches a volunteer early | Fix the paper process and rehearse again. Consider software only if paper can't do it. |
| Readers disagree about later items on more than 3 of the 18 real forms, or miss the later item in more than 1 of their 6 readings of a made-up form | Rewrite the marking rules and rehearse again |
| A reader can't follow the reasoning on more than 3 of the 18 real forms | Redesign the decision form |
| None of these | Propose the comparison study, which needs its own approval |
| At least 14 of 20 pages have usable copies at both dates, and at least 57 of the 60 repeated searches and page extracts match | Consider specifying a public-source case |
| Fewer pages or matches than that | Use another archive or stay with fictional cases |

Eighteen forms are enough to find problems with the kit. They can't show whether the method works.

## 9. Quality requirements

| Area | Requirement |
| --- | --- |
| Time | One session fits in 90 minutes, so two cases take each volunteer about three hours. The rehearsal measures this. |
| Reading | A round packet is no longer than two pages. |
| Plain language | After the briefing, someone new to sourcing can explain the decision in their own words. |
| Accessibility | Sheets work in black and white at 12-point type or larger, with a tagged digital copy for screen readers. |
| Privacy | No names on forms, and no volunteer records in this repository. |
| Security | No keys in this repository, chats or logs. |
| Cost | No software cost for the exercise. At most 150 credits for the test. The monthly limit is in [TAVILY-CREDITS.md](./TAVILY-CREDITS.md). |
| Versions | Every sheet in a kit shows the same version number. |

## 10. People and services needed

| Need | For | Cost | If unavailable |
| --- | --- | --- | --- |
| Five people | Rehearsal | Their time | Run a walkthrough with three: the project lead, the second reviewer and one volunteer |
| Tavily account that includes Snapshot | Snapshot test | Up to 150 free credits | Skip the test |
| Internet Archive | Checking dates and replacing missing copies | Free | Set the item aside |
| GitHub | Documents and reviews | Free | Use local copies |

If this is still too much for January, rehearse one case instead of two. That is one 90-minute session.

## 11. Version 1 is done when

- [ ] Both cases pass the second reviewer's checks.
- [ ] The second reviewer has run a session from the guide.
- [ ] Two readers have marked every form before its reveal, and their agreement is reported.
- [ ] The rehearsal note says what happened and what should change.
- [ ] The Snapshot test note is finished, or the reason the test didn't run is recorded.
- [ ] This repository contains no keys, volunteer records or raw captures.

There is no public website to deploy, because the concept rules out deployment at this stage.

## 12. Open questions

| ID | Question | Who can answer | Needed by |
| --- | --- | --- | --- |
| OQ-01 | Who is the second reviewer? | Project lead | Before the cases are written |
| OQ-02 | Which three volunteers can come in January? | Project lead | Before a date is set |
| OQ-03 | Does the CoLab's Tavily account include Snapshot? | The first call will show it | Before the test |
| OQ-04 | Are the numbers in section 8 the right ones? | Project lead and second reviewer | Specification review |
| OQ-05 | Would publishing rehearsal results, or using the kit in a class, count as research on participants? | NYU's human-subjects review office | Before volunteers are recruited |
| OQ-06 | May the project publish results about Snapshot? | Tavily | Before publication |
| OQ-07 | Does anyone involved have ties to the companies whose policy pages are used? | Everyone involved | Before a case uses those pages |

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
