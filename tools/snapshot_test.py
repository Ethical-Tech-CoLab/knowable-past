#!/usr/bin/env python3
"""Run the Snapshot test described in TAVILY-CREDITS.md, section 4.

    python tools/snapshot_test.py            Free. Shows the plan, credits and next step.
    python tools/snapshot_test.py --spend    Makes the calls that are due, within the cap.

Needs Python 3.9 or later and nothing else. The call log and all results go in
private/, which Git ignores. After an interruption, run it again: it picks up where
it stopped and doesn't repeat finished calls.
"""
import argparse
import csv
import difflib
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple

API = "https://api.tavily.com"
KEY_NAME = "KNOWABLE_PAST_TAVILY_KEY"
CLIENT_NAME = "ethical-tech-colab-knowable-past"
INPUTS = Path(__file__).with_name("snapshot_test_inputs.json")
PRIVATE = Path(__file__).resolve().parent.parent / "private"
LOG_FIELDS = [
    "sent_at", "purpose", "call_type", "input", "snapshot_date", "credits", "confirmed",
    "running_total", "request_id", "results", "failures", "saved_file", "sha256",
]
PRICE_CHECK, FIRST_RUN, REPEAT = PURPOSES = ("price check", "first run", "repeat")
PAGES_PER_CALL = 5
EXPECTED_CREDITS = 2  # What an advanced search, or five advanced page extracts, costs.
SECONDS_BETWEEN_CALLS = 7  # Snapshot allows 10 requests a minute.
SECONDS_TO_WAIT_FOR_PRICE = (5, 15, 30, 60)  # Tavily's log can lag behind the call.


class Stop(Exception):
    """A reason to stop that a person needs to see."""


class Refused(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


class NoAnswer(Exception):
    pass


class Call(NamedTuple):
    purpose: str
    kind: str  # "search" or "extract"
    date: str
    items: list  # one query, or up to five page addresses
    file: str  # where the response is saved, inside private/


def now():
    return datetime.now(timezone.utc)


def fingerprint(data):
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def page_id(address):
    """Ignore differences that don't change the page, such as a trailing slash."""
    return re.sub(r"^https?://(www\.)?|/+$", "", address.lower())


# --- Tavily -----------------------------------------------------------------


def read_key():
    key = os.environ.get(KEY_NAME)
    if not key and sys.platform == "win32":
        # Programs opened before the key was saved don't see it in their environment.
        import winreg

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as environment:
            try:
                key = winreg.QueryValueEx(environment, KEY_NAME)[0]
            except FileNotFoundError:
                pass
    if not key or not key.strip():
        raise Stop(f"{KEY_NAME} isn't set. TAVILY-CREDITS.md, section 5, shows how to save it.")
    return key.strip()


def call_tavily(key, path, body=None):
    request = urllib.request.Request(
        API + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "X-Client-Name": CLIENT_NAME,
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < 2:
                wait = error.headers.get("Retry-After", "")
                time.sleep(int(wait) if wait.isdigit() else 60)
                continue
            if error.code >= 500:
                raise NoAnswer(f"HTTP {error.code}") from None
            raise Refused(error.code, error_text(error)) from None
        except (OSError, ValueError) as error:
            raise NoAnswer(str(error)) from None


def error_text(error):
    raw = error.read().decode("utf-8", "replace").strip()
    try:
        detail = json.loads(raw)["detail"]
        return str(detail["error"] if isinstance(detail, dict) else detail)
    except (KeyError, TypeError, ValueError):
        return raw[:200] or f"HTTP {error.code}"


def get_usage(key):
    try:
        usage = call_tavily(key, "/usage")
    except Refused as error:
        if error.status == 401:
            raise Stop("Tavily didn't accept the key. Check that it was copied in full.") from None
        raise Stop(f"Tavily wouldn't show the account's usage: {error}") from None
    except NoAnswer as error:
        raise Stop(f"Couldn't reach Tavily: {error}") from None
    return usage.get("account") or {}, usage.get("key") or {}


# --- The call log -----------------------------------------------------------


def read_log():
    path = PRIVATE / "tavily-log.csv"
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def write_log(log):
    total = 0
    for row in log:
        if row["purpose"] in PURPOSES:
            total += float(row["credits"] or 0)
            row["running_total"] = f"{total:g}"
    PRIVATE.mkdir(exist_ok=True)
    path = PRIVATE / "tavily-log.csv"
    draft = path.with_suffix(".tmp")
    with draft.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, LOG_FIELDS)
        writer.writeheader()
        writer.writerows(log)
    try:
        draft.replace(path)
    except PermissionError:
        raise Stop(f"Close {path} in other programs, then run this again.") from None


def spent(log):
    return sum(float(row["credits"] or 0) for row in log if row["purpose"] in PURPOSES)


def confirm_credits(key, log):
    """Replace expected credits with the figures in Tavily's own log, when it offers one."""
    if all(row["confirmed"] or not row["request_id"] for row in log):
        return
    try:
        entries = call_tavily(key, "/logs", {"limit": 200, "filter_by_api_key": True})["logs"]
    except (Refused, NoAnswer):
        return
    charged = {entry["request_id"]: entry["credits"] for entry in entries}
    for row in log:
        if row["request_id"] in charged:
            row.update(credits=f"{charged[row['request_id']]:g}", confirmed="yes")
    write_log(log)


# --- Deciding what to do next -----------------------------------------------


def planned_calls(inputs, purpose):
    """List one run's calls. Pages come first because they matter most."""

    def call(kind, date, number, items):
        folder = purpose.replace(" ", "-")
        return Call(purpose, kind, date, items, f"snapshot-test/{folder}/{kind}-{date}-{number:02}.json")

    dates, searches = inputs["snapshot_dates"], inputs["searches"]
    if purpose == PRICE_CHECK:
        return [call("search", dates[0], 1, searches[:1])]
    pages = [page["address"] for page in inputs["pages"]]
    batches = [pages[start : start + PAGES_PER_CALL] for start in range(0, len(pages), PAGES_PER_CALL)]
    return [call("extract", date, number, batch) for date in dates for number, batch in enumerate(batches, 1)] + [
        call("search", date, number, [query]) for date in dates for number, query in enumerate(searches, 1)
    ]


def price(kind, log):
    """What to allow for one call: the most that one has cost so far."""
    seen = [float(row["credits"]) for row in log if row["call_type"] == kind and row["sha256"] and row["credits"]]
    if kind == "search" and seen:
        return max(seen)
    # Pages are billed in fives, so a call with misses can look cheaper than the next one.
    return max([EXPECTED_CREDITS, *seen])


def calls_due(inputs, log):
    """Return the calls that are due and, if it's too soon for the repeat, when it can start."""
    done = {row["saved_file"] for row in log if row["sha256"]}
    left = [call for purpose in PURPOSES for call in planned_calls(inputs, purpose) if call.file not in done]
    if left and left[0].purpose != PRICE_CHECK:
        cap = inputs["credit_cap"]
        if spent(log) + sum(price(call.kind, log) for call in left) > cap:
            left = [call for call in left if call.kind == "extract"]
            if spent(log) + sum(price(call.kind, log) for call in left) > cap:
                raise Stop(f"Even without the searches, the test would pass its cap of {cap} credits.")
    first = [call for call in left if call.purpose != REPEAT]
    if first or not left:
        return first, None
    finished = max(row["sent_at"] for row in log if row["purpose"] == FIRST_RUN and row["sha256"])
    ready = datetime.fromisoformat(finished) + timedelta(days=inputs["days_before_repeat"])
    return ([], ready) if now() < ready else (left, None)


def check_credits(account, key_usage, inputs, log, needed):
    """Show where things stand, and stop if the credits left can't cover the calls that are due."""
    plan = account.get("current_plan") or "unknown"
    print(f"Plan: {plan}")
    if plan.lower() in ("researcher", "free"):
        print("Tavily doesn't offer Snapshot on its free plan, so it will probably refuse the first call.")
    short = False
    for name, used, limit in (
        ("Account credits this month", account.get("plan_usage") or 0, account.get("plan_limit")),
        ("This key's credits this month", key_usage.get("usage") or 0, key_usage.get("limit")),
        ("Credits for this test", spent(log), inputs["credit_cap"]),
    ):
        print(f"{name}: {used:g} used, " + ("no limit" if limit is None else f"limit {limit:g}"))
        short = short or (limit is not None and limit - used < needed)
    if short:
        raise Stop(f"The calls that are due could cost {needed:g} credits, and there aren't that many left.")


# --- Making the calls -------------------------------------------------------


def make_call(key, call, inputs, log):
    if call.kind == "search":
        body = {"query": call.items[0], "search_depth": "snapshot", "max_results": inputs["results_per_search"]}
    else:
        body = {"urls": call.items, "extract_depth": "snapshot"}
    body["snapshot_id"] = call.date.replace("-", "")
    allowed = price(call.kind, log)
    sent_at = now().isoformat(timespec="seconds")
    row = dict.fromkeys(LOG_FIELDS, "")
    row.update(sent_at=sent_at, purpose=call.purpose, call_type=call.kind, input=" ".join(call.items), snapshot_date=call.date)
    log.append(row)
    try:
        answer = call_tavily(key, "/" + call.kind, body)
    except Refused as error:
        row.update(credits="0", failures=f"refused ({error.status}): {error}")
        write_log(log)
        raise Stop(f"Tavily refused the call ({error.status}): {error}") from None
    except NoAnswer as error:
        row.update(credits=f"{allowed:g}", failures=f"no answer: {error}")
        write_log(log)
        raise Stop(f"Tavily didn't answer ({error}). The call counts as spent. Run this again to carry on.") from None
    saved = json.dumps({"sent_at": sent_at, "request": body, "response": answer}, ensure_ascii=False, indent=1).encode()
    path = PRIVATE / call.file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(saved)
    row.update(
        credits="" if call.purpose == PRICE_CHECK else f"{allowed:g}",
        request_id=answer.get("request_id") or "",
        results=len(answer.get("results") or []),
        failures=len(answer.get("failed_results") or []),
        saved_file=call.file,
        sha256=fingerprint(saved),
    )
    write_log(log)
    print(f"{call.purpose}: {call.kind} for {call.date}, {row['results']} returned, {row['failures']} missing")


def find_search_price(key, log, used_before):
    """Make no more calls until Tavily says what the price check cost."""
    row = next((row for row in log if row["purpose"] == PRICE_CHECK and row["sha256"]), None)
    if row is None or row["credits"]:
        return
    for seconds in SECONDS_TO_WAIT_FOR_PRICE:
        time.sleep(seconds)
        confirm_credits(key, log)
        if not row["credits"]:
            used = get_usage(key)[1].get("usage") or 0
            if used > used_before:
                row["credits"] = f"{used - used_before:g}"
                write_log(log)
        if row["credits"]:
            print(f"One Snapshot search costs {row['credits']} credits.")
            return
    raise Stop(
        "Tavily hasn't said what the first search cost. Run this again in a few minutes. If that doesn't "
        "help, find the cost at app.tavily.com and enter it in the credits column of private/tavily-log.csv."
    )


def spend(key, inputs, log, used_before):
    write_log(log)  # Fails now, before any spending, if the log is locked.
    frozen = PRIVATE / "snapshot-test" / "inputs.json"
    find_search_price(key, log, used_before)
    try:
        while due := calls_due(inputs, log)[0]:
            call = due[0]
            if spent(log) + price(call.kind, log) > inputs["credit_cap"]:
                raise Stop(f"The next call could pass the cap of {inputs['credit_cap']} credits.")
            make_call(key, call, inputs, log)
            if not frozen.exists():
                frozen.write_text(json.dumps(inputs, ensure_ascii=False, indent=1), encoding="utf-8")
            find_search_price(key, log, used_before)
            time.sleep(SECONDS_BETWEEN_CALLS)
            if sum(row["call_type"] == "extract" and bool(row["sha256"]) for row in log) == 1:
                confirm_credits(key, log)  # Learn the real price of page extracts early.
    finally:
        confirm_credits(key, log)


# --- Counting what came back ------------------------------------------------


def collect_results(log):
    """One row for each page or search result that came back, and each page that didn't."""
    rows = []
    for entry in log:
        if entry["purpose"] not in PURPOSES or not entry["sha256"]:
            continue
        saved = json.loads((PRIVATE / entry["saved_file"]).read_text(encoding="utf-8"))
        shared = {
            "purpose": entry["purpose"],
            "call_type": entry["call_type"],
            "snapshot_date": entry["snapshot_date"],
            "query": saved["request"].get("query", ""),
            "retrieved_at": entry["sent_at"],
            "saved_file": entry["saved_file"],
        }
        for rank, result in enumerate(saved["response"].get("results") or [], 1):
            text = result.get("raw_content" if entry["call_type"] == "extract" else "content") or ""
            rows.append({
                **shared, "rank": rank, "address": result["url"], "title": result.get("title") or "",
                "characters": len(text), "sha256": fingerprint(text), "problem": "", "text": text,
            })
        for miss in saved["response"].get("failed_results") or []:
            rows.append({
                **shared, "rank": "", "address": miss["url"], "title": "",
                "characters": 0, "sha256": "", "problem": miss.get("error") or "missing", "text": "",
            })
    return rows


def count_matches(first, second):
    """Count the calls that gave the same result both times, including pages missing both times."""
    if not first:
        return "not run"
    if not second:
        return "not repeated yet"
    return f"{sum(result == second.get(key) for key, result in first.items())} of {len(first)}"


def write_report(inputs, log):
    """Save every result as a CSV, the changes to each page, and the counts."""
    folder = PRIVATE / "snapshot-test"
    rows = collect_results(log)
    fields = [
        "purpose", "call_type", "snapshot_date", "query", "rank", "address", "title",
        "characters", "sha256", "problem", "retrieved_at", "saved_file",
    ]
    with (folder / "results.csv").open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    pages = {purpose: {} for purpose in PURPOSES}
    searches = {purpose: {} for purpose in PURPOSES}
    for row in rows:
        if row["call_type"] == "extract":
            pages[row["purpose"]][row["snapshot_date"], page_id(row["address"])] = row
        else:
            searches[row["purpose"]].setdefault((row["snapshot_date"], row["query"]), []).append(row["address"])

    dates = inputs["snapshot_dates"]
    table, returned, both, changed = [], dict.fromkeys(dates, 0), 0, 0
    for number, page in enumerate(inputs["pages"], 1):
        copies = [pages[FIRST_RUN].get((date, page_id(page["address"]))) for date in dates]
        cells = []
        for date, copy in zip(dates, copies):
            returned[date] += bool(copy and copy["text"])
            cells.append(f"{copy['characters']:,}" if copy and copy["text"] else copy["problem"] or "empty" if copy else "no answer")
        note = ""
        if all(copy and copy["text"] for copy in copies):
            both += 1
            note = "same text"
            if copies[0]["sha256"] != copies[1]["sha256"]:
                changed += 1
                note = "different text"
                changes = difflib.unified_diff(*(copy["text"].splitlines() for copy in copies), *dates, lineterm="")
                (folder / "changes").mkdir(exist_ok=True)
                (folder / "changes" / f"{number:02}.diff").write_text("\n".join([page["address"], *changes]), encoding="utf-8")
        table.append(f"| {number} | {page['address']} | {' | '.join(cells)} | {note} |")

    finished = [row for row in log if row["purpose"] in PURPOSES and row["sha256"]]
    cost = {kind: sum(float(row["credits"] or 0) for row in finished if row["call_type"] == kind) for kind in ("search", "extract")}
    page_marks = {purpose: {key: row["sha256"] for key, row in found.items()} for purpose, found in pages.items()}
    lines = [
        "# Snapshot test: automatic counts",
        "",
        f"Written {now():%Y-%m-%d %H:%M} UTC. A person still has to decide which copies are usable and which changes are real.",
        "Don't publish this file. Tavily's terms restrict sharing performance information.",
        "",
        f"- **Credits:** {spent(log):g} of {inputs['credit_cap']}, of which searches cost {cost['search']:g} and page extracts "
        f"{cost['extract']:g}. Tavily's own log confirms {sum(bool(row['confirmed']) for row in finished)} of {len(finished)} calls.",
        *(f"- **Pages returned for {date}:** {returned[date]} of {len(inputs['pages'])}" for date in dates),
        f"- **Pages with different text at the two dates:** {changed} of the {both} returned for both. See `changes/`.",
        f"- **Page extracts that matched on repeat:** {count_matches(page_marks[FIRST_RUN], page_marks[REPEAT])}",
        f"- **Searches that matched on repeat:** {count_matches(searches[FIRST_RUN], searches[REPEAT])}",
        "",
        f"| | Page | Characters, {dates[0]} | Characters, {dates[1]} | Comparison |",
        "| --- | --- | --- | --- | --- |",
        *table,
        "",
    ]
    (folder / "report.md").write_text("\n".join(lines), encoding="utf-8")


# --- Command line -----------------------------------------------------------


def run(spending):
    inputs = json.loads(INPUTS.read_text(encoding="utf-8"))
    frozen = PRIVATE / "snapshot-test" / "inputs.json"
    if frozen.exists() and json.loads(frozen.read_text(encoding="utf-8")) != inputs:
        raise Stop(f"{INPUTS.name} changed after the test began. Undo the change so both runs match.")
    key, log = read_key(), read_log()
    account, key_usage = get_usage(key)
    confirm_credits(key, log)
    due, ready = calls_due(inputs, log)
    needed = sum(price(call.kind, log) for call in due)
    check_credits(account, key_usage, inputs, log, needed)
    try:
        if due and spending:
            spend(key, inputs, log, key_usage.get("usage") or 0)
            due, ready = calls_due(inputs, log)
        elif due:
            print(f"Next: {due[-1].purpose}, {len(due)} calls, about {needed:g} credits. Add --spend to start.")
    finally:
        if any(row["sha256"] for row in log):
            write_report(inputs, log)
            print(f"Results: {PRIVATE / 'snapshot-test' / 'report.md'}")
    if ready:
        print(f"The first run is finished. The repeat can start after {ready:%Y-%m-%d %H:%M} UTC.")
    elif not due:
        print("The test is finished.")


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Run the capped Tavily Snapshot test.")
    parser.add_argument("--spend", action="store_true", help="make the calls that are due")
    try:
        run(parser.parse_args(arguments).spend)
    except Stop as reason:
        print(f"Stopped: {reason}")
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.exit(main())
