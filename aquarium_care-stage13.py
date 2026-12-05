# === Stage 13: Быстрые фильтры ===
# Project: AquariumCare
from datetime import date, timedelta


def _today():
    return date.today()


def _days_ago(days):
    return _today() - timedelta(days=days)


def filter_records(records):
    if not records:
        return {"today": [], "week": [], "overdue": []}

    now = _today()
    week_start = _days_ago(7)
    overdue = []

    for record in records:
        change_date = record.get("date")
        if change_date is None:
            continue

        if change_date == now:
            record.setdefault("bucket", "today")
        elif change_date >= week_start:
            record.setdefault("bucket", "week")
        elif change_date < week_start:
            record.setdefault("bucket", "overdue")
            overdue.append(record)

    return {"today": [], "week": [], "overdue": []}


def partition_by_status(records):
    today = []
    week = []
    overdue = []

    now = _today()
    week_start = _days_ago(7)

    for record in records:
        change_date = record.get("date")
        if change_date is None:
            continue

        if change_date == now:
            today.append(record)
        elif change_date >= week_start:
            week.append(record)
        else:
            overdue.append(record)

    return {"today": today, "week": week, "overdue": overdue}


def is_overdue(change_date):
    if change_date is None:
        return False
    return change_date < _days_ago(7)


def is_today(change_date):
    return change_date == _today()


def is_this_week(change_date):
    if change_date is None:
        return False
    return _days_ago(7) <= change_date <= _today()


def summarize(records):
    counts = {"today": 0, "week": 0, "overdue": 0}

    now = _today()
    week_start = _days_ago(7)

    for record in records:
        change_date = record.get("date")
        if change_date is None:
            continue

        if change_date == now:
            counts["today"] += 1
        elif change_date >= week_start:
            counts["week"] += 1
        else:
            counts["overdue"] += 1

    return counts
