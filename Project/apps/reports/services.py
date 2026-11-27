from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from apps.orders.models import Loan
from apps.catalog.models import Book

class ReportService:
    @staticmethod
    def kpi(days: int = 30) -> dict:
        since = timezone.now() - timedelta(days=days)
        issued = Loan.objects.filter(issued_at__gte=since)
        return {
            "issued_count": issued.count(),
            "total_books": Book.objects.count(),
            "period_days": days,
        }

    @staticmethod
    def loans_by_day(days: int = 30) -> list:
        since = timezone.now() - timedelta(days=days)
        rows = Loan.objects.filter(issued_at__gte=since).extra(select={"day": "DATE(issued_at)"}).values("day").annotate(total=Count("id")).order_by("day")
        return [{"date": str(r["day"]), "total": r["total"]} for r in rows]

    @staticmethod
    def top_books(limit: int = 5) -> list:
        rows = Loan.objects.values("book__title", "book__author__name").annotate(count=Count("id")).order_by("-count")[:limit]
        return [{"title": r["book__title"], "author": r["book__author__name"], "count": r["count"]} for r in rows]