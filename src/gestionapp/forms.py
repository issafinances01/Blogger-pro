from django import forms
from .models import Student, BlogPost

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['student_use', 'title', 'content', 'date', 'thumbnail']

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }



