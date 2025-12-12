from django import forms
from django.core.exceptions import ValidationError

from account.models import Student, Teacher
from django.forms.models import ModelForm


class StudentForm(ModelForm):
    username = forms.CharField(widget=forms.TextInput())
    password = forms.CharField(widget=forms.PasswordInput())
    firstname = forms.CharField(widget=forms.TextInput())
    lastname = forms.CharField(widget=forms.TextInput())
    middlename = forms.CharField(widget=forms.TextInput())
    type = 'S'
    course = forms.CharField(widget=forms.TextInput())
    year = forms.CharField(widget=forms.TextInput())
    department = forms.CharField(widget=forms.NumberInput())

    def __init__(self, *args, **kwargs):
        super(StudentForm, self).__init__(*args, **kwargs)
        self.instance.type = self.type
        self.fields['middlename'].required = False

    def clean_year(self):
        year = self.cleaned_data['year']
        if int(year) > 5 or int(year) < 0:
            raise ValidationError('Year must be between 1 and 5')
        else:
            return year

    class Meta:
        model = Student
        fields = [
            'username',
            'firstname',
            'lastname',
            'middlename',
            'course',
            'year',
            'department',
            'password'
        ]


class TeacherForm(ModelForm):
    username = forms.CharField(widget=forms.TextInput())
    password = forms.CharField(widget=forms.PasswordInput())
    firstname = forms.CharField(widget=forms.TextInput())
    lastname = forms.CharField(widget=forms.TextInput())
    middlename = forms.CharField(widget=forms.TextInput())
    type = 'T'
    age = forms.IntegerField(widget=forms.NumberInput())

    def __init__(self, *args, **kwargs):
        super(TeacherForm, self).__init__(*args, **kwargs)
        self.instance.type = self.type
        self.fields['middlename'].required = False


    class Meta:
        model = Teacher
        fields = [
            'username',
            'firstname',
            'lastname',
            'middlename',
            'age',
            'password'
        ]