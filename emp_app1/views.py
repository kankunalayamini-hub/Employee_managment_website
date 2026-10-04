from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from emp_app1.forms import *
from emp_app1.models import *
from django.http import HttpResponse
import csv
# Create your views here.

def Homeview(request):
    return render(request ,'app/home.html')


def loginview(request):
    form = AuthenticationForm()
    if request.method=="POST":
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('hr_manage')
        else:
            pass
    return render(request,'app/hr_login.html',{'f':form})

@login_required
def hr_mangeview(request):
    return render(request,'app/hr_manage.html')

def Employeeview(request):
    return render(request,'app/employee.html')
#employee form
def Employee_view(request):
    forms=EmployeeForm()
    if request.method=='POST':
        forms = EmployeeForm(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect('/hr_manage')
    return render(request,'app/forms.html',{'f':forms})

#employeee table 
def table_view(request):
    data=Employee.objects.all()
    return render(request,'app/table.html',{'e':data})

def Updateview(request,id):
    emp = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('/table')
    return render(request,'app/data.html',{'f':emp})

def Deleteview(request,id):
    emp = get_object_or_404(Employee, id=id)
    emp.delete()
    return redirect('/table')


#latest_news form
def Latest_newsview(request):
    form=Latest_newsForm()
    if request.method=='POST':
        form = Latest_newsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/hr_manage')
    return render(request,'app/latest_news.html',{'f':form})


 #latest_news table  
def latest_newstable_view(request):
    data = Latest_news.objects.all()
    return render(request,'app/latest_newstable.html',{'e':data})

#calender form
def Calenderview(request):
    form=CalenderForm()
    if request.method=='POST':
        form = CalenderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/hr_manage')
    return render(request,'app/calender.html',{'f':form})

#calender table
def calendertable_view(request):
    data=Calender.objects.all()
    return render(request,'app/calendertable.html',{'e':data})
    
#Download csv file
def Download_csv(request):
    response=HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment;filename="employeeslist.csv"'
    employees=Employee.objects.all()
    writer=csv.writer(response)
    writer.writerow(['ENAME','EMP_ID','DESIGNATION','DATE','PACKAGE','EXPERIENCE'])
    
    for emp in employees:
        writer.writerow([emp.ename, emp.emp_id, emp.designation, emp.date, emp.package, emp.experience])
    return response
