# Copilot instructions for The Knowable Past

The Knowable Past is an Ethical Tech CoLab research project. People revisit a decision using only evidence that could have been found by a chosen date. This repository is public.

## Documents, in order of precedence

1. `CONCEPT-IDEA.md`: why this exists and for whom
2. `SPECIFICATION.md`: what version 1 does
3. `PLAN.md` and `BACKLOG.md`: how and in what order

`RESEARCH.md` is background and doesn't override these. If a request conflicts with an approved document, say so and stop.

## Review gates

- A document is approved only when a named person says so. Never fill in a verdict, reviewer, date or checkbox on someone's behalf.
- Don't start a document before the previous one is approved unless the project lead asks. Mark an early draft as waiting.
- Propose changes to approved documents in a pull request. Never edit them silently.
- Label guesses "(inferred)" and undecided choices "proposed".

## Evidence

- Don't invent facts, dates, sources or citations. Give the source link and the date you checked it.
- Keep the event date, publication date and capture date separate. A date printed on a page doesn't prove when it was public.
- Don't treat a missing page as proof of concealment, or an omitted supplier as proof it was dropped.
- Use invented people, companies and factories in cases. Don't profile or accuse real ones.

## Tavily

- Follow `TAVILY-CREDITS.md`. The limit is 300 credits a month, with initial development and testing exempt. Pay-as-you-go stays off.
- Log every paid call before making the next one, and never go past a test's own cap.
- Read the key only from `KNOWABLE_PAST_TAVILY_KEY`. Never print it, log it or ask for it in chat.
- Don't use `TAVILY_API_KEY` or a Tavily MCP server for this project's evidence. They can spend other projects' credits, and they don't keep our log.
- Never put names or personal details of workers, witnesses or organizers in a query.

## Public repository

- Keep participant records, raw page captures and Tavily test results in `private/`, which Git ignores.
- Use one branch per change and conventional commit messages (`docs:`, `feat:`, `fix:`, `chore:`).
