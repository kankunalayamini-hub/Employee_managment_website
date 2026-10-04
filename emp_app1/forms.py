from django import forms
from emp_app1.models import Employee,Latest_news,Calender

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

class Latest_newsForm(forms.ModelForm):
    class Meta:
        model=Latest_news
        fields = '__all__'


class CalenderForm(forms.ModelForm):
    class Meta:
        model=Calender
        fields = '__all__'

