from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models


class EmployeeManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class Employee(AbstractBaseUser, PermissionsMixin):
    GENDER_CHOICES = [("M", "Male"), ("F", "Female"), ("O", "Other")]
    MARITAL_STATUS_CHOICES = [
        ("M", "Married"),
        ("U", "Un-Married"),
        ("W", "Widow/Widower"),
        ("D", "Divorced"),
    ]
    QUALIFICATION_CHOICES = [
        ("IL", "Illiterate"),
        ("NMT", "Non-Matric"),
        ("MT", "Matric"),
        ("SSC", "Senior-Secondary"),
        ("UG", "Graduate/Undergraduate"),
        ("PG", "Postgraduate"),
        ("DOC", "Doctorate"),
        ("TEC", "Technical (Professional)"),
    ]

    name = models.CharField(max_length=100)
    employee_code = models.CharField(max_length=30, unique=True , blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    mobile = models.CharField(max_length=10, blank=True, null=True, validators=[RegexValidator(r"^\d{10}$")])
    email = models.EmailField(unique=True)
    other_email = models.EmailField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    marital_status = models.CharField(max_length=1, choices=MARITAL_STATUS_CHOICES, blank=True, null=True)
    qualification = models.CharField(max_length=3, choices=QUALIFICATION_CHOICES, blank=True, null=True)
    aadhar = models.CharField(max_length=12, unique=True, blank=True, null=True, validators=[RegexValidator(r"^\d{12}$")])
    pan = models.CharField(
        max_length=10,
        unique=True,
        blank=True,
        null=True,
        validators=[RegexValidator(r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$")],
    )
    uan = models.CharField(max_length=12, blank=True, null=True, validators=[MinLengthValidator(12)])
    esic_ip_number = models.CharField(max_length=17, blank=True, null=True)
    role = models.CharField(max_length=100, blank=True, null=True)
    department = models.CharField(max_length=100 , blank=True, null=True)
    designation = models.CharField(max_length=100 , blank=True, null=True)
    join_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    bank_account_number = models.CharField(max_length=34 , blank=True, null=True)
    bank_ifsc = models.CharField(max_length=11 , blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = EmployeeManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return self.email
