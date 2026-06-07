from rest_framework import serializers
from api.models.employee import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    qualification_display = serializers.CharField(source="get_qualification_display", read_only=True)
    marital_status_display = serializers.CharField(source="get_marital_status_display", read_only=True)
    gender_display = serializers.CharField(source="get_gender_display", read_only=True)

    class Meta:
        model = Employee
        fields = "__all__"
        read_only_fields = ["created_at", "updated_at"]


class EmployeeAuthSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "id",
            "name",
            "email",
            "employee_code",
            "role",
            "department",
            "designation",
            "is_active",
            "is_staff",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields
