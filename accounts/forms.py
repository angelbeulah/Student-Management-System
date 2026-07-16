from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction

from .models import CustomUser
from students.models import Student, Department, course


class RegisterForm(UserCreationForm):

    dob = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"})
    )

    gender = forms.ChoiceField(
        choices=Student.GENDER_CHOICES
    )

    cgpa = forms.DecimalField(
        max_digits=4,
        decimal_places=2
    )

    # Student's own phone number (stored on Student model)
    student_phone = forms.CharField(
        max_length=15,
        label="Phone Number",
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.all()
    )

    courses = forms.ModelMultipleChoiceField(
        queryset=course.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    photo = forms.ImageField(
        required=False
    )

    class Meta:
        model = CustomUser
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "phone",           # CustomUser phone (optional, for account contact)
            "role",
            "profile_picture",
            "password1",
            "password2",
        )

    def clean_student_phone(self):
        phone = self.cleaned_data.get("student_phone")
        # Check uniqueness against existing Student records
        if Student.objects.filter(phone=phone).exists():
            raise forms.ValidationError("A student with this phone number already exists.")
        return phone

    def clean_cgpa(self):
        cgpa = self.cleaned_data.get("cgpa")
        if cgpa is not None and (cgpa < 0 or cgpa > 10):
            raise forms.ValidationError("CGPA must be between 0 and 10.")
        return cgpa

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data["email"]
        user.phone = self.cleaned_data.get("phone", "")
        user.role = self.cleaned_data["role"]

        if self.cleaned_data.get("profile_picture"):
            user.profile_picture = self.cleaned_data["profile_picture"]

        if commit:
            user.save()

            student = Student.objects.create(
                user=user,
                first_name=self.cleaned_data["first_name"],
                last_name=self.cleaned_data["last_name"],
                email=self.cleaned_data["email"],
                phone=self.cleaned_data["student_phone"],
                dob=self.cleaned_data["dob"],
                gender=self.cleaned_data["gender"],
                cgpa=self.cleaned_data["cgpa"],
                department=self.cleaned_data["department"],
                photo=self.cleaned_data.get("photo"),
            )

            student.courses.set(self.cleaned_data["courses"])

        return user
