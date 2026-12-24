# Tavily credits: how this project would use them

| Field | Value |
| --- | --- |
| Status | Proposed · no CoLab credits have been spent |
| Needs a decision from | The project lead and the owner of the CoLab's Tavily account |
| Facts checked | 2026-12-23, against Tavily's public documentation and terms |
| Related | [CONCEPT-IDEA.md](./CONCEPT-IDEA.md) · [RESEARCH.md](./RESEARCH.md) |

## 1. What is proposed

1. **Spend nothing on the first exercise.** The fictional supplier cases run on paper.
2. **Give this project its own key, limited to 250 credits a month.** That is about $2 at Tavily's pay-as-you-go rate.
3. **Run one Snapshot test, capped at 150 credits.** It checks whether Snapshot can supply dated evidence from public AI policy pages, which helps answer [Q6 in the concept](./CONCEPT-IDEA.md#9-open-questions).
4. **Use free access for background reading.** Tavily's [keyless mode](https://docs.tavily.com/documentation/keyless) runs ordinary searches and page extracts without an account. A test search worked on December 23, 2026.

## 2. What the account owner needs to confirm

None of this can be checked without signing in.

| Question | Why it matters |
| --- | --- |
| Who owns the account? | Only the owner can see billing or change the plan. |
| Which plan is it on? | Snapshot needs a paid plan or pay-as-you-go. The free plan doesn't include it. |
| Did Tavily donate or discount the credits? | If so, publications that rely on Tavily should say so. |
| Which other projects spend from it? | All keys in an account draw on one plan. At least seven other CoLab projects contain code that calls Tavily. |

## 3. What calls cost

| Call | Credits | Use in this project |
| --- | --- | --- |
| Search, basic | 1 per search | Default for ordinary search |
| Search, advanced | 2 per search | Only when basic misses something important |
| Extract, basic | 1 per 5 pages | Default for reading pages |
| Extract, advanced | 2 per 5 pages | Only when basic can't read a page |
| Snapshot search and extract | **Not published** | Snapshot test only |
| Map, Crawl and Research | Varies; one Research request can cost up to 250 | Not used |

The free plan includes 1,000 credits a month. Pay-as-you-go costs $0.008 a credit once a plan's credits run out. Failed page extracts are free.

The CoLab's shared `tavily.py` script uses advanced search and extract unless told otherwise, so it costs twice as much as it needs to. It also can't call Snapshot or record credits. Don't use it for this project's evidence without changes.

## 4. Snapshot test budget

These figures assume Snapshot costs the same as advanced search and extract. The first call will show the real price.

| Step | Amount | Credits |
| --- | --- | --- |
| Check the price with one search | 1 search | 2 |
| Extract 20 policy pages at two dates | 40 pages | 16 |
| Run 10 searches at two dates | 20 searches | 40 |
| Repeat both at least a week later | 40 pages and 20 searches | 56 |
| **Total** | | **114** |

Stop at 150 credits. If the real price would push the total past that, skip the searches and run only the page extracts. Snapshot allows 10 requests a minute by default.

## 5. Setup steps

The account owner does steps 1 to 3. The key holder does steps 4 to 6.

1. **Check the plan.** Sign in at [app.tavily.com](https://app.tavily.com), choose the CoLab organization and note its plan.
2. **On the free plan, decide on pay-as-you-go.** Snapshot won't run without it or a paid plan. Set a pay-as-you-go limit at the same time, because once the free credits run out, every key in the account can add charges up to that limit.
3. **Create a key named `knowable-past`** and set its credit limit to 250. On an annual plan, also turn on monthly resets for key limits.
4. **Save the key without showing it.** Run this in PowerShell 7 and paste the key when asked. Never paste it into a chat, an issue or a file in this repository.

   ```powershell
   $k = Read-Host 'Tavily key' -MaskInput
   [Environment]::SetEnvironmentVariable('KNOWABLE_PAST_TAVILY_KEY', $k, 'User')
   Remove-Variable k
   ```

   Keep this project-specific name. Other CoLab scripts read `TAVILY_API_KEY`, so a key saved under that name could be spent by any of them.

5. **Open a new terminal and check the limit.** Tavily doesn't list this as a charged call.

   ```powershell
   $h = @{ Authorization = "Bearer $env:KNOWABLE_PAST_TAVILY_KEY" }
   Invoke-RestMethod https://api.tavily.com/usage -Headers $h | ConvertTo-Json
   ```

   `key.limit` should say 250. If it says `null`, the key has no limit, so go back to step 3. `account.current_plan` shows the plan.

6. **Once the test is approved, check the Snapshot price.** This runs one search, then looks up what it cost.

   ```powershell
   $h = @{ Authorization = "Bearer $env:KNOWABLE_PAST_TAVILY_KEY"; 'X-Client-Name' = 'ethical-tech-colab-knowable-past' }
   $search = @{ query = 'OpenAI usage policies'; search_depth = 'snapshot'; snapshot_id = '20261024'; max_results = 5 } | ConvertTo-Json
   $r = Invoke-RestMethod https://api.tavily.com/search -Method Post -Headers $h -ContentType 'application/json' -Body $search
   "$($r.results.Count) results for request $($r.request_id)"
   $logs = @{ limit = 5; filter_by_api_key = $true } | ConvertTo-Json
   (Invoke-RestMethod https://api.tavily.com/logs -Method Post -Headers $h -ContentType 'application/json' -Body $logs).logs |
     Format-Table timestamp, endpoint, depth, credits, request_id
   ```

If a key is ever exposed, delete it in the Tavily dashboard and create a new one.

## 6. Rules for every paid call

- **Check before spending.** Add the most the call could cost to the running total. If that passes the cap, don't make the call.
- **Leave people out of queries.** Don't include names, contact details or facts about the health, ethnicity, religion, union membership or immigration status of workers, witnesses or organizers. Tavily can keep and use queries.
- **Log it in `private/tavily-log.csv`** before making the next one:

  ```text
  sent_at,purpose,call_type,input,snapshot_date,credits,running_total,request_id,results,failures,saved_file,sha256
  ```

- **Save what came back,** not only the question. Tavily can change how Snapshot works, so a repeat may not match.
- **Keep the key with CoLab maintainers.** Volunteers and students don't get it.

Using a Tavily MCP server doesn't meet these rules. It can set default search options, but its documentation doesn't describe a spending cap or a log for each project.

## 7. Terms that affect the research

This is a plain reading of the [terms](https://www.tavily.com/terms) dated May 4, 2026 and the [acceptable use policy](https://www.tavily.com/acceptable-use-policy), not legal advice. Whoever handles CoLab contracts should confirm it.

| Where | What it says | What this project would do |
| --- | --- | --- |
| §2 | API access can't be shared with third parties without Tavily's written consent. | Only CoLab maintainers use the key. An app that searches for students might be allowed under §3.5; ask first. |
| §3.2(x) | Customers can't disclose "performance information or analysis relating to the Services". | Keep results about Snapshot's coverage or repeatability in `private/` until Tavily agrees in writing. |
| §8.2 and acceptable use | Requests can't include government IDs, health records or other sensitive personal data. | Follow the query rule in section 6. |
| §9.2 | Tavily can store and use what customers send. | Treat every query as disclosed. |
| §17.5 | Tavily can use a customer's name and logo, and customers agree to help with a quote and case study. | Ask Tavily to waive this for the research, and disclose the relationship. |
| Not addressed | The terms don't say whether returned pages can be republished. | Publish links, dates, hashes and short quotations, not page text. |

## 8. Questions for Tavily

1. How many credits does a Snapshot search or extract cost?
2. Can you show when each page was captured? Responses give the snapshot date but not a capture date.
3. Which sites, languages and regions does a snapshot cover?
4. Can you provide dates before October 24, 2026?
5. How long will a snapshot stay available, and may we keep copies of the pages it returns?
6. May we publish results about coverage and repeatability?
7. Do you offer research credits or an academic partnership, and what would you expect in return?

Tavily also offers [free access for students](https://docs.tavily.com/faq/faq), which could suit a later class exercise.

## 9. Decisions

| Decision | Who decides | Date | Decision |
| --- | --- | --- | --- |
| Limit the project to 250 credits a month | Project lead | Pending | Not decided |
| Turn on pay-as-you-go, if the plan needs it | Account owner | Pending | Not decided |
| Run the Snapshot test, up to 150 credits | Project lead and account owner | Pending | Not decided |

## Sources

All checked December 23, 2026: [credits and pricing](https://docs.tavily.com/documentation/api-credits) · [Snapshot](https://docs.tavily.com/documentation/snapshot-api) · [organizations, keys and limits](https://docs.tavily.com/documentation/platform/managing-organizations) · [usage endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/usage) · [logs endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/logs) · [MCP server](https://docs.tavily.com/documentation/mcp) · [terms](https://www.tavily.com/terms) · [acceptable use policy](https://www.tavily.com/acceptable-use-policy)
