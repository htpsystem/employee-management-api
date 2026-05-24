from django.db import models

from api.models.employee import Employee


class EmployeeDocument(models.Model):
    DOCUMENT_TYPES = [
        ("AADHAAR", "Aadhaar"),
        ("PAN", "PAN"),
        ("BANK", "Bank Proof"),
        ("EDU", "Education Proof"),
        ("OTHER", "Other"),
    ]
    VERIFICATION_STATUS = [("PENDING", "Pending"), ("VERIFIED", "Verified"), ("REJECTED", "Rejected")]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="documents")
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    document_number = models.CharField(max_length=100, blank=True, null=True)
    file_url = models.URLField(blank=True, null=True)
    verification_status = models.CharField(max_length=10, choices=VERIFICATION_STATUS, default="PENDING")
    remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


class PayrollRun(models.Model):
    month = models.DateField(help_text="Use first day of month")
    status = models.CharField(max_length=15, choices=[("DRAFT", "Draft"), ("LOCKED", "Locked")], default="DRAFT")
    created_at = models.DateTimeField(auto_now_add=True)


class PayrollItem(models.Model):
    payroll_run = models.ForeignKey(PayrollRun, on_delete=models.CASCADE, related_name="items")
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    basic = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    hra = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    allowances = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)


class EpfSubmission(models.Model):
    payroll_run = models.OneToOneField(PayrollRun, on_delete=models.CASCADE, related_name="epf_submission")
    employee_contribution = models.DecimalField(max_digits=12, decimal_places=2)
    employer_contribution = models.DecimalField(max_digits=12, decimal_places=2)
    reference_number = models.CharField(max_length=100, blank=True, null=True)
    submitted_at = models.DateTimeField(blank=True, null=True)


class EsicSubmission(models.Model):
    payroll_run = models.OneToOneField(PayrollRun, on_delete=models.CASCADE, related_name="esic_submission")
    employee_contribution = models.DecimalField(max_digits=12, decimal_places=2)
    employer_contribution = models.DecimalField(max_digits=12, decimal_places=2)
    reference_number = models.CharField(max_length=100, blank=True, null=True)
    submitted_at = models.DateTimeField(blank=True, null=True)


class SalaryDisbursement(models.Model):
    payroll_run = models.OneToOneField(PayrollRun, on_delete=models.CASCADE, related_name="salary_disbursement")
    bank_name = models.CharField(max_length=100, default="PNB Corporate Account")
    file_generated = models.BooleanField(default=False)
    status = models.CharField(
        max_length=15,
        choices=[("INITIATED", "Initiated"), ("PROCESSED", "Processed"), ("FAILED", "Failed")],
        default="INITIATED",
    )
    initiated_at = models.DateTimeField(auto_now_add=True)
