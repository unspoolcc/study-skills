#!/usr/bin/env python3
"""Spread study units over the days before an exam.

Usage: python3 plan.py --exam YYYY-MM-DD --units N [--today YYYY-MM-DD]

Prints one line per day: the new unit(s) to study and earlier units to review (1, 3 and 7 days after first study).
The day before the exam is kept for mixed review. Standard library only.
"""
import argparse
import datetime as dt
import math
import sys


def build(today, exam, units):
    days = (exam - today).days  # study days available before exam day
    if days <= 0:
        return None, "The exam is today or already past: review everything in one sitting instead."
    study_days = max(days - 1, 1) if days > 1 else 1  # keep the eve for review when possible
    per_day = max(1, math.ceil(units / study_days))
    # Spread units evenly over the study days (unit i starts on day floor(i * study_days / units)).
    start = {}
    for i in range(units):
        start.setdefault(i * study_days // units, []).append(i + 1)
    plan, first_seen = [], {}
    for d in range(days):
        date = today + dt.timedelta(days=d)
        new = start.get(d, []) if d < study_days else []
        for n in new:
            first_seen[n] = d
        review = sorted(k for k, s in first_seen.items() if d - s in (1, 3, 7) and k not in new)
        is_eve = days > 1 and d == days - 1
        if is_eve:
            review = "mixed review: everything you missed"
        elif not new and not review and first_seen:
            review = "free day: redo any quick check you missed"
        plan.append((d + 1, date, new, review))
    plan.append((days + 1, exam, ["EXAM"], "2-minute skim of the summary"))
    note = f"{per_day} units a day (more than one a day: fewer days than units)." if per_day > 1 else ""
    return plan, note


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("--exam", required=True)
    p.add_argument("--units", required=True, type=int)
    p.add_argument("--today")
    a = p.parse_args(argv)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    exam = dt.date.fromisoformat(a.exam)
    plan, note = build(today, exam, a.units)
    if plan is None:
        print(note)
        return 1
    for day, date, new, review in plan:
        new_s = ", ".join(str(n) for n in new) or "-"
        rev_s = review if isinstance(review, str) else (", ".join(map(str, review)) or "-")
        print(f"Day {day:2d}  {date:%a %d %b %Y}  new: {new_s:10}  review: {rev_s}")
    if note:
        print(note)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
