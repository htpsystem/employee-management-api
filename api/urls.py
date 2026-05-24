from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.viewsets.address import AddressViewSet
from api.viewsets.auth import AuthViewSet
from api.viewsets.employee import EmployeeViewSet
from api.viewsets.hr_ops import (
    EmployeeDocumentViewSet,
    PayrollRunViewSet,
    PayrollItemViewSet,
    EpfSubmissionViewSet,
    EsicSubmissionViewSet,
    SalaryDisbursementViewSet,
)

router = DefaultRouter()
router.register(r"employees", EmployeeViewSet)
router.register(r"addresses", AddressViewSet)
router.register(r"auth", AuthViewSet, basename="auth")
router.register(r"employee-documents", EmployeeDocumentViewSet)
router.register(r"payroll-runs", PayrollRunViewSet)
router.register(r"payroll-items", PayrollItemViewSet)
router.register(r"epf-submissions", EpfSubmissionViewSet)
router.register(r"esic-submissions", EsicSubmissionViewSet)
router.register(r"salary-disbursements", SalaryDisbursementViewSet)

urlpatterns = [path("", include(router.urls))]
