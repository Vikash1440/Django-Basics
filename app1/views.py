from django.shortcuts import render,get_object_or_404
from django.http import Http404,HttpResponse
from .models import Employee
def home(req):
    employees=Employee.objects.all()
    # print(employees)
    return render(req,'index.html',{'employees':employees})
    
def  employee_details(req,pk):
    
    employee=get_object_or_404(Employee,pk=pk)

    return render(req,'employee_detail.html',{'employee':employee})