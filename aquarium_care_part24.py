# === Stage 24: Месячный отчёт ===
# Project: AquariumCare
from datetime import datetime, timedelta

def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()

def format_date(value):
    return value.strftime("%Y-%m-%d")

class MonthlyReport:
    def __init__(self, current_month, previous_month=None):
        self.current_month = current_month
        self.previous_month = previous_month

    def month_name(self):
        return self.current_month.strftime("%B %Y")

    def is_previous(self, other):
        return other is not None and other.month == self.current_month.month - 1 and other.year == self.current_month.year

    def summary(self, water_measurements):
        if not water_measurements:
            return None
        values = [m for m in water_measurements if m["date"] == format_date(self.current_month)]
        if not values:
            return None
        total = sum(values)
        count = len(values)
        return {"total": total, "count": count, "average": total / count}

    def comparison(self, current_summary, previous_summary):
        if not current_summary or not previous_summary:
            return None
        delta = current_summary["total"] - previous_summary["total"]
        if previous_summary["total"] == 0:
            percent = 0
        else:
            percent = (delta / previous_summary["total"]) * 100
        return {"absolute": delta, "percent": percent}

def build_monthly_report(water_measurements, target_month):
    current_month = target_month
    previous_month = target_month - timedelta(days=1)
    while previous_month.month == 1 and previous_month.year < target_month.year:
        previous_month = previous_month - timedelta(days=1)
    report = MonthlyReport(current_month, previous_month)
    return report
