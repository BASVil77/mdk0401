from rest_framework.views import APIView
from rest_framework.response import Response
from .services import ReportService

class KPIApiView(APIView):
    def get(self, request):
        return Response(ReportService.kpi(int(request.GET.get("days", 30))))

class RevenueByDayApiView(APIView):
    def get(self, request):
        return Response(ReportService.loans_by_day(int(request.GET.get("days", 30))))

class TopModelsApiView(APIView):
    def get(self, request):
        return Response(ReportService.top_books(int(request.GET.get("limit", 5))))