from rest_framework import serializers
from students.models import Student, Department, course
from accounts.models import CustomUser
class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "phone",
            "role",
        ]


class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = "__all__"
        
class courseSerializer(serializers.ModelSerializer):

    class Meta:
        model = course
        fields = "__all__"


class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    department = DepartmentSerializer(read_only=True)
    courses = courseSerializer(many=True)

    class Meta:
        model = Student
        fields = [
            "id",
            "user",
            "dob",
            "gender",
            "cgpa",
            "photo",
            "department",
            "courses",

        ]

class StudentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            "id",
            "user",
            "dob",
            "gender",
            "cgpa",
            "photo",
            "department",
            "courses",
        ]