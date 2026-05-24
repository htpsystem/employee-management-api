from rest_framework import serializers
from api.models import EmployeeDocument, PayrollRun, PayrollItem, EpfSubmission, EsicSubmission, SalaryDisbursement


class EmployeeDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDocument
        fields = "__all__"


class PayrollItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PayrollItem
        fields = "__all__"


class PayrollRunSerializer(serializers.ModelSerializer):
    items = PayrollItemSerializer(many=True, read_only=True)

    class Meta:
        model = PayrollRun
        fields = "__all__"


class EpfSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EpfSubmission
        fields = "__all__"


class EsicSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EsicSubmission
        fields = "__all__"


class SalaryDisbursementSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryDisbursement
        fields = "__all__"
