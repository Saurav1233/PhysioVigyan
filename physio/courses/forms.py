# courses/forms.py
from django import forms
from .models import Course, Tag, Prerequisite, Learning

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        exclude = ['creator', 'date']
        widgets = {
            'course_description': forms.Textarea(attrs={'rows': 4}),
            'course_price': forms.NumberInput(attrs={'min': 0, 'step': 0.01}),
            'discount': forms.NumberInput(attrs={'min': 0, 'max': 100}),
            'length': forms.NumberInput(attrs={'min': 1}),
        }

# Forms for properties
class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        exclude = ['course']

class PrerequisiteForm(forms.ModelForm):
    class Meta:
        model = Prerequisite
        exclude = ['course']

class LearningForm(forms.ModelForm):
    class Meta:
        model = Learning
        exclude = ['course']