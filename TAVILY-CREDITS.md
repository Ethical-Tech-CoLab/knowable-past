# Tavily credits: how this project uses them

| Field | Value |
| --- | --- |
| Status | Decided December 23, 2026 · no CoLab credits spent yet |
| Decided by | Yorke E. Rhodes III, project lead and owner of the CoLab's Tavily account |
| Facts checked | 2026-12-23, against Tavily's public documentation and terms |
| Related | [CONCEPT-IDEA.md](./CONCEPT-IDEA.md) · [RESEARCH.md](./RESEARCH.md) |

## 1. What was decided

1. **The project can use 300 credits a month.** Initial development and testing is exempt from this limit.
2. **Pay-as-you-go stays off.** The CoLab uses the free credits it already has.
3. **The Snapshot test can run,** up to its own cap of 150 credits. It checks whether Snapshot can supply dated evidence from public AI policy pages, which helps answer [Q6 in the concept](./CONCEPT-IDEA.md#9-open-questions).

Two things need no credits at all. The fictional supplier cases run on paper, and background reading can use Tavily's [keyless mode](https://docs.tavily.com/documentation/keyless), which runs ordinary searches and page extracts without an account.

## 2. What is still unknown

**Does the account include Snapshot?** Tavily offers it only on paid plans and pay-as-you-go. If the CoLab's free credits come from Tavily's standard free plan, Tavily will probably refuse the first Snapshot call, and the test will stop there. The choices would then be to ask Tavily for access, allow a small amount of pay-as-you-go, or skip the test.

**How much do other projects use?** Every key in an account draws on the same credits, and at least seven other CoLab projects contain code that calls Tavily.

## 3. What calls cost

| Call | Credits | Use in this project |
| --- | --- | --- |
| Search, basic | 1 per search | Default for ordinary search |
| Search, advanced | 2 per search | Only when basic misses something important |
| Extract, basic | 1 per 5 pages | Default for reading pages |
| Extract, advanced | 2 per 5 pages | Only when basic can't read a page |
| Snapshot search and extract | **Not published** | Snapshot test only |
| Map, Crawl and Research | Varies; one Research request can cost up to 250 | Not used |

Tavily's standard free plan includes 1,000 credits a month. With pay-as-you-go off, calls stop when an account's credits run out and start again when they reset on the first of the month. Failed page extracts are free.

The CoLab's shared `tavily.py` script uses advanced search and extract unless told otherwise, so it costs twice as much as it needs to. It also can't call Snapshot or record credits. Don't use it for this project's evidence without changes.

## 4. The Snapshot test

[`tools/snapshot_test.py`](./tools/snapshot_test.py) runs the test. Its pages, searches and dates are fixed in [`tools/snapshot_test_inputs.json`](./tools/snapshot_test_inputs.json) and can't change once the first call succeeds.

- **Dates:** October 24, 2026, the earliest Snapshot offers, and December 19, eight weeks later.
- **Pages:** 20 AI policy pages from 11 publishers, four of them not in English. The Internet Archive has a readable copy of every page by each date, so a page Snapshot can't return is a gap in Snapshot.
- **Searches:** five look for a policy on the list, and five are open questions.

Microsoft's pages are left out because the CoLab's website lists Microsoft among the organisations behind its work.

The budget assumes Snapshot costs the same as advanced search and extract:

| Step | Amount | Credits |
| --- | --- | --- |
| Check the price with one search | 1 search | 2 |
| Extract 20 policy pages at two dates | 40 pages | 16 |
| Run 10 searches at two dates | 20 searches | 40 |
| Repeat both at least a week later | 40 pages and 20 searches | 56 |
| **Total** | | **114** |

The script keeps to the budget:

- It makes one search, then waits until Tavily reports what that cost.
- It never makes a call that could take the test past 150 credits. If the real price would, it skips the searches and runs only the page extracts.
- It stops if the account's free credits can't cover the calls that are due.

## 5. Setup steps

The account owner does steps 1 and 2 once. Whoever runs the test does steps 3 and 4 on the same computer.

1. **Create a key.** Sign in at [app.tavily.com](https://app.tavily.com), choose the CoLab's organization if you belong to more than one, and create a key named `knowable-past` with a limit of 300 credits. If the account has an annual plan, also turn on monthly resets for key limits.
2. **Save it without showing it.** Run this in PowerShell 7 and paste the key when asked. Never paste it into a chat, an issue or a file in this repository.

   ```powershell
   [Environment]::SetEnvironmentVariable('KNOWABLE_PAST_TAVILY_KEY', (Read-Host 'Tavily key' -MaskInput), 'User')
   ```

   Keep this project-specific name. Other CoLab scripts read `TAVILY_API_KEY`, so a key saved under that name could be spent by any of them.

3. **Check the account.** This makes no paid calls. It shows the plan, the credits left and what comes next.

   ```powershell
   python tools/snapshot_test.py
   ```

4. **Run the test.** Calls are spaced to stay within Tavily's limit, so the first run takes about five minutes. Use the same command for the repeat, at least seven days later.

   ```powershell
   python tools/snapshot_test.py --spend
   ```

   Results go in `private/snapshot-test/`. Start with `report.md`.

If initial development or testing needs more than 300 credits in a month, raise the key's limit for that month and then set it back. If a key is ever exposed, delete it in the Tavily dashboard and create a new one.

## 6. Rules for every paid call

- **Check before spending.** Add the most the call could cost to the running total. If that passes the cap, don't make the call.
- **Leave people out of queries.** Don't include names, contact details or facts about the health, ethnicity, religion, union membership or immigration status of workers, witnesses or organizers. Tavily can keep and use queries.
- **Log it in `private/tavily-log.csv`** before making the next one:

  ```text
  sent_at,purpose,call_type,input,snapshot_date,credits,confirmed,running_total,request_id,results,failures,saved_file,sha256
  ```

  `credits` is the expected cost until Tavily's own log confirms it.

- **Save what came back,** not only the question. Tavily can change how Snapshot works, so a repeat may not match.
- **Keep the key with CoLab maintainers.** Volunteers and students don't get it.

Using a Tavily MCP server doesn't meet these rules. It can set default search options, but its documentation doesn't describe a spending cap or a log for each project.

## 7. Terms that affect the research

This is a plain reading of the [terms](https://www.tavily.com/terms) dated May 4, 2026 and the [acceptable use policy](https://www.tavily.com/acceptable-use-policy), not legal advice. Whoever handles CoLab contracts should confirm it.

| Where | What it says | What this project does |
| --- | --- | --- |
| §2 | API access can't be shared with third parties without Tavily's written consent. | Only CoLab maintainers use the key. An app that searches for students might be allowed under §3.5; ask first. |
| §3.2(x) | Customers can't disclose "performance information or analysis relating to the Services". | Keep results about Snapshot's coverage or repeatability in `private/` until Tavily agrees in writing. |
| §8.2 and acceptable use | Requests can't include government IDs, health records or other sensitive personal data. | Follow the query rule in section 6. |
| §9.2 | Tavily can store and use what customers send. | Treat every query as disclosed. |
| §17.5 | Tavily can use a customer's name and logo, and customers agree to help with a quote and case study. | Ask Tavily to waive this for the research. Say in publications that the CoLab's credits are free. |
| Not addressed | The terms don't say whether returned pages can be republished. | Publish links, dates, hashes and short quotations, not page text. |

## 8. Questions for Tavily

1. Does the CoLab's account include Snapshot? If not, could you add it for this research?
2. How many credits does a Snapshot search or extract cost?
3. Can you show when each page was captured? Responses give the snapshot date but not a capture date.
4. Which sites, languages and regions does a snapshot cover?
5. Can you provide dates before October 24, 2026?
6. How long will a snapshot stay available, and may we keep copies of the pages it returns?
7. May we publish results about coverage and repeatability?
8. Do you offer research credits or an academic partnership, and what would you expect in return?

Tavily also offers [free access for students](https://docs.tavily.com/faq/faq), which could suit a later class exercise.

## 9. Decisions

| Decision | Decided by | Date | Outcome |
| --- | --- | --- | --- |
| Limit the project to 300 credits a month | Yorke E. Rhodes III, project lead | 2026-12-23 | **Approved.** Initial development and testing is exempt. |
| Turn on pay-as-you-go | Yorke E. Rhodes III, account owner | 2026-12-23 | **Not needed.** It stays off. |
| Run the Snapshot test, up to 150 credits | Yorke E. Rhodes III, in both roles | 2026-12-23 | **Approved.** |

## Sources

All checked December 23, 2026: [credits and pricing](https://docs.tavily.com/documentation/api-credits) · [Snapshot](https://docs.tavily.com/documentation/snapshot-api) · [organizations, keys and limits](https://docs.tavily.com/documentation/platform/managing-organizations) · [usage endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/usage) · [logs endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/logs) · [MCP server](https://docs.tavily.com/documentation/mcp) · [terms](https://www.tavily.com/terms) · [acceptable use policy](https://www.tavily.com/acceptable-use-policy)
