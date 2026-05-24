from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from api.models import EmployeeDocument, PayrollRun, PayrollItem, EpfSubmission, EsicSubmission, SalaryDisbursement
from api.serializers.hr_ops import (
    EmployeeDocumentSerializer,
    PayrollRunSerializer,
    PayrollItemSerializer,
    EpfSubmissionSerializer,
    EsicSubmissionSerializer,
    SalaryDisbursementSerializer,
)


class EmployeeDocumentViewSet(viewsets.ModelViewSet):
    queryset = EmployeeDocument.objects.all().select_related("employee")
    serializer_class = EmployeeDocumentSerializer


class PayrollRunViewSet(viewsets.ModelViewSet):
    queryset = PayrollRun.objects.all().prefetch_related("items")
    serializer_class = PayrollRunSerializer

    @action(detail=True, methods=["post"])
    def calculate(self, request, pk=None):
        payroll_run = self.get_object()
        for item in PayrollItem.objects.filter(payroll_run=payroll_run):
            item.net_pay = item.basic + item.hra + item.allowances - item.deductions
            item.save(update_fields=["net_pay"])
        return Response({"message": "Payroll calculated successfully"})

    @action(detail=True, methods=["post"])
    def lock(self, request, pk=None):
        payroll_run = self.get_object()
        payroll_run.status = "LOCKED"
        payroll_run.save(update_fields=["status"])
        return Response({"message": "Payroll locked successfully"})


class PayrollItemViewSet(viewsets.ModelViewSet):
    queryset = PayrollItem.objects.all().select_related("payroll_run", "employee")
    serializer_class = PayrollItemSerializer


class EpfSubmissionViewSet(viewsets.ModelViewSet):
    queryset = EpfSubmission.objects.all().select_related("payroll_run")
    serializer_class = EpfSubmissionSerializer


class EsicSubmissionViewSet(viewsets.ModelViewSet):
    queryset = EsicSubmission.objects.all().select_related("payroll_run")
    serializer_class = EsicSubmissionSerializer


class SalaryDisbursementViewSet(viewsets.ModelViewSet):
    queryset = SalaryDisbursement.objects.all().select_related("payroll_run")
    serializer_class = SalaryDisbursementSerializer
