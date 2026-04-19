from django import forms
from .models import AssignedCourse

class AssignedCourseForm(forms.ModelForm):
    class Meta:
        model = AssignedCourse
        fields = ['department', 'course', 'schedule']