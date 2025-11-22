from urllib import request
from django.shortcuts import render,redirect     
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from EMSapp.forms import DepartmentForm, PositionForm, SalaryscaleForm, TaxesForm, DeductionsForm, AllowancesForm, EmployeeForm, PayrollForm, PayslipForm,LoginForm
from .models import Department, Position, Salaryscale, Taxes, Deductions, Allowances, Employee, Payroll, Payslip
from django.contrib.auth import authenticate, login
from .forms import EmployeeForm, SalaryForm


@login_required
def index_view(request):
    return render(request, 'index3.html')



@login_required
def employee_list_view(request):
     employees = Employee.objects.all()
     return render(request,'employee_list.html', {'employees': employees})     

@login_required
def add_department_view(request):
     if request.method =="POST":
          department_form = DepartmentForm(request.POST)

          if department_form.is_valid():
               department_form.save()
               messages.success(request, 'Department added successfully')
               return redirect('add_department_page')

     department_form =DepartmentForm()
     department = Department.objects.all()

     context = {
          "form" : department_form,
          'department' : department
     }
     return render(request,"add_department.html", context)


@login_required
def add_position_view(request):
    if request.method == "POST":
        position_form = PositionForm(request.POST)

        if position_form.is_valid():
            position_form.save()
            messages.success(request, "Position added successfully")
            return redirect('add_position_page')

    position_form = PositionForm()
    positions = Position.objects.all()

    context = {
        "form": position_form,
        "positions": positions,
    }

    return render(request, "add_position.html", context)

@login_required
def add_salaryscale_view(request):
     if request.method == "POST":
          salaryscale_form =SalaryscaleForm(request.POST)

          if salaryscale_form.is_valid():
               salaryscale_form.save()
               messages.success(request, "Salary scale added successfully")
               return redirect('add_salaryscale_page')

     salaryscale_form =SalaryscaleForm()
     salaryscales = Salaryscale.objects.all()

     context = {
          "form" : salaryscale_form,
          'salaryscales' : salaryscales
     }
     return render(request,"add_salaryscale.html", context)
@login_required
def add_taxes_view(request):
     if request.method == "POST":
          taxes_form =TaxesForm(request.POST)

          if taxes_form.is_valid():
               taxes_form.save()
               messages.success(request, "Taxes added successfully")
               return redirect('add_taxes_page')

     taxes_form =TaxesForm()
     taxes = Taxes.objects.all()

     context = {
          "form" : taxes_form,
          "taxes" : taxes,
     }
     return render(request,"add_taxes.html", context)

@login_required
def add_deductions_view(request):
     if request.method == "POST":
          deductions_form = DeductionsForm(request.POST)

          if deductions_form.is_valid():
               deductions_form.save()
               messages.success(request, "Deductions added successfully")
               return redirect('add_deductions_page')

     deductions_form = DeductionsForm()
     deductions = Deductions.objects.all()

     context = {
          "form" : deductions_form,
          "deductions" : deductions
     }
     return render(request,"add_deductions.html", context)

@login_required
def add_allowances_view(request):
     if request.method == "POST":
          allowances_form =AllowancesForm(request.POST)

          if allowances_form.is_valid():
               allowances_form.save()
               messages.success(request, "Allowances added successfully")
               return redirect('add_allowances_page')

     allowances_form =AllowancesForm()
     allowances = Allowances.objects.all()

     context = {
          "form" : allowances_form,
          'allowances' : allowances,
     }
     return render(request,"add_allowances.html", context)
        
@login_required
def add_payroll_view(request):
    message = ''

    if request.method == "POST":
        payroll_form = PayrollForm(request.POST)

        if payroll_form.is_valid():
            payroll_form.save()
            messages.success(request, "Payroll added successfully")
            return redirect('add_payroll_page')  # OK to redirect after saving
        else:
            print(payroll_form.errors)  # <-- DEBUG HERE
    else:
        payroll_form = PayrollForm()

    payrolls = Payroll.objects.all()

    context = {
        "form": payroll_form,
        "payrolls": payrolls,
    }
    return render(request, "add_payroll.html", context)


      
@login_required
def add_payslip_view(request):
     if request.method == "POST":
          payslip_form = PayslipForm(request.POST)

          if payslip_form.is_valid():
               payslip_form.save()
               messages.success(request, "Payslip added successfully")
               return redirect('add_payslip_page')

     payslip_form = PayslipForm()
     payslip = Payslip.objects.all()

     context = {
          "form" : payslip_form,
          "payslip" : payslip
     }
     return render(request,"add_payslip.html", context)

@login_required
def add_employee_view(request):
     if request.method == "POST":
            employee_form = EmployeeForm(request.POST)
            if employee_form.is_valid():
                 employee_form.save()
                 messages.success(request, "Employee added successfully")
                 return redirect('add_employee_page')

     employee_form = EmployeeForm()
     employees = Employee.objects.all()

     context = {
          "form" : employee_form,
          "employees" : employees,
     }
     return render(request, "add_employee.html", context)

@login_required
def edit_allowances_view(request,allowances_id):
     allowances = Allowances.objects.get(id=allowances_id)
     if request.method == "POST":
          allowances_form = AllowancesForm(request.POST, instance=allowances)
          if allowances_form.is_valid():
               allowances_form.save()
               messages.success(request, "Allowances updated successfully")
               return redirect('add_allowances_page')
     else:
          allowances_form = AllowancesForm(instance=allowances)
     context = {
          "allowances_form" : allowances_form,
          "allowances" : allowances,
                }
     return render(request, "edit_allowances.html", context)

@login_required
def edit_deductions_view(request,deductions_id):
     message = ""
     deductions = Deductions.objects.get(id=deductions_id)
     if request.method == "POST":
          deductions_form = DeductionsForm(request.POST, instance=deductions)
          if deductions_form.is_valid():
               deductions_form.save()
               message = "deductions updated successfully"
          else :
               message = "form has valid data"
     else:
          deductions_form = DeductionsForm(instance=deductions)
     context = {
          "form" : deductions_form,
          "message" : message,
          "deductions" : deductions,
     }
     return render(request, "edit_deductions.html", context)

@login_required
def edit_deductions_view(request,deductions_id):
     deductions = Deductions.objects.get(id=deductions_id)
     if request.method == "POST":
          deductions_form = DeductionsForm(request.POST, instance=deductions)
          if deductions_form.is_valid():
               deductions_form.save()
               message = "deductions updated successfully"
          else :
               message = "form has valid data"
     else:
          deductions_form = DeductionsForm(instance=deductions)
     context = {
          "form" : deductions_form,
          "msg" : message,
          "deductions" : deductions,
     }
     return render(request, "edit_deductions.html", context)

@login_required
def edit_deductions_view(request,deductions_id):
     deductions = Deductions.objects.get(id=deductions_id)
     if request.method == "POST":
          deductions_form = DeductionsForm(request.POST, instance=deductions)
          if deductions_form.is_valid():
               deductions_form.save()
               messages.success(request, "Deductions updated successfully")
               return redirect('add_deductions_page')
     else:
          deductions_form = DeductionsForm(instance=deductions)
     context = {
          "form" : deductions_form,
          "deductions" : deductions,
     }
     return render(request, "edit_deductions.html", context)

@login_required
def edit_department_view(request,department_id):
     department = Department.objects.get(id=department_id)
     if request.method == "POST":
          department_form = DepartmentForm(request.POST, instance=department)
          if department_form.is_valid():
               department_form.save()
               messages.success(request, "Department updated successfully")
               return redirect('add_department_page')
     else:
          department_form = DepartmentForm(instance=department)
     context = {
          "form" : department_form,
          "department" : department,
     }
     return render(request, "edit_department.html", context)

@login_required
def edit_employee_view(request,employee_id):
    employee = Employee.objects.get(id=employee_id)
    if request.method == "POST":
        employee_form = EmployeeForm(request.POST, instance=employee)
        if employee_form.is_valid():
            employee_form.save()
            messages.success(request, "Employee updated successfully")
            return redirect('add_employee_page')
    else:
        employee_form = EmployeeForm(instance=employee)
    context = {
        "form" : employee_form,
        "employee" : employee,
    }
    return render(request, "edit_employee.html", context)

@login_required
def edit_payroll_view(request,payroll_id):
     payroll = Payroll.objects.get(id=payroll_id)
     if request.method == "POST":
          payroll_form = PayrollForm(request.POST, instance=payroll)
          if payroll_form.is_valid():
               payroll_form.save()
               messages.success(request, "Payroll updated successfully")
               return redirect('add_payroll_page')
     else:
          payroll_form = PayrollForm(instance=payroll)
     context = {
          "form" : payroll_form,
          "payroll" : payroll,
     }
     return render(request, "edit_payroll.html", context)

@login_required
def edit_payslip_view(request,payslip_id):
     payslip = Payslip.objects.get(id=payslip_id)
     if request.method == "POST":
          payslip_form = PayslipForm(request.POST, instance=payslip)
          if payslip_form.is_valid():
               payslip_form.save()
               messages.success(request, "Payslip updated successfully")
               return redirect('add_payslip_page')
     else:
          payslip_form = PayslipForm(instance=payslip)
     context = {
          "form" : payslip_form,
          "payslip" : payslip,
     }
     return render(request, "edit_payslip.html", context)

@login_required
def edit_position_view(request,position_id):
     position = Position.objects.get(id=position_id)
     if request.method == "POST":
          position_form = PositionForm(request.POST, instance=position)
          if position_form.is_valid():
               position_form.save()
               messages.success(request, "Position updated successfully")
               return redirect('add_position_page')
     else:
          position_form = PositionForm(instance=position)
     context = {
          "form" : position_form,
          "position" : position,
     }
     return render(request, "edit_position.html", context)

@login_required
def edit_salaryscale_view(request,salaryscale_id):
     salaryscale = Salaryscale.objects.get(id=salaryscale_id)
     if request.method == "POST":
          salaryscale_form = SalaryscaleForm(request.POST, instance=salaryscale)
          if salaryscale_form.is_valid():
               salaryscale_form.save()
               messages.success(request, "Salary scale updated successfully")
               return redirect('add_salaryscale_page')
     else:
          salaryscale_form = SalaryscaleForm(instance=salaryscale)
     context = {
          "form" : salaryscale_form,
          "salaryscale" : salaryscale,
     }
     return render(request, "edit_salaryscale.html", context)

@login_required
def edit_taxes_view(request,taxes_id):
     taxes = Taxes.objects.get(id=taxes_id)
     if request.method == "POST":
          taxes_form = TaxesForm(request.POST, instance=taxes)
          if taxes_form.is_valid():
               taxes_form.save()
               messages.success(request, "Taxes updated successfully")
               return redirect('add_taxes_page')
     else:
          taxes_form = TaxesForm(instance=taxes)
     context = {
          "form" : taxes_form,
          "taxes" : taxes,
     }
     return render(request, "edit_taxes.html", context)

@login_required
def delete_allowances_view(request,allowances_id):
     allowances = Allowances.objects.get(id=allowances_id)
     allowances.delete()
     return redirect('add_allowances_page')

@login_required
def delete_deductions_view(request,deductions_id):
     deductions = Deductions.objects.get(id=deductions_id)
     deductions.delete()
     return redirect('add_deductions_page')

@login_required
def delete_department_view(request,department_id):
     department = Department.objects.get(id=department_id)
     department.delete()
     messages.success(request, "Department deleted successfully")
     return redirect('add_department_page')

@login_required
def delete_employee_view(request,employee_id):
     employee = Employee.objects.get(id=employee_id)
     employee.delete()
     messages.success(request, "Employee deleted successfully")
     return redirect('add_employee_page')

@login_required
def delete_payroll_view(request,payroll_id):
     payroll = Payroll.objects.get(id=payroll_id)
     payroll.delete()
     messages.success(request, "Payroll deleted successfully")
     return redirect('add_payroll_page')

@login_required
def delete_payslip_view(request,payslip_id):
     payslip = Payslip.objects.get(id=payslip_id)
     payslip.delete()
     messages.success(request, "Payslip deleted successfully")
     return redirect('add_payslip_page')

@login_required
def delete_position_view(request, position_id):
    position = Position.objects.get( id=position_id)
    position.delete()
    messages.success(request, "Position deleted successfully")
    return redirect('add_position_page')

@login_required
def delete_salaryscale_view(request,salaryscale_id):
     salaryscale = Salaryscale.objects.get(id=salaryscale_id)
     salaryscale.delete()
     messages.success(request, "Salaryscale deleted successfully")
     return redirect('add_salaryscale_page')

@login_required
def delete_taxes_view(request,taxes_id):
     taxes = Taxes.objects.get(id=taxes_id)
     taxes.delete()
     messages.success(request, "Taxes deleted successfully")
     return redirect('add_taxes_page')

def signup_view(request):
     message = ""
     if request.method == "POST":
          sign_up_form = UserCreationForm(request.POST)
          if sign_up_form.is_valid():
               sign_up_form.save()
               message = "user created successfully"
          else :
               message = "form has valid data"

     else:
               sign_up_form = UserCreationForm()

     context = {
          "form" : sign_up_form,
          "template_name" :"signup.html",
          "msg" : message,
             }
          
     return render(request, "registration/sign_up.html", context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome {username}!")
                return redirect('index_page')
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'registration/login.html', {'form': form})

@login_required
def calculate_employee_salary(request):
    salary = None
    employee = None
    if request.method == 'POST':
        form = SalaryForm(request.POST)
        if form.is_valid():
            employee = form.cleaned_data['employee']
            hours = form.cleaned_data['hours_worked']
            if employee.rate_per_hour:
                salary = employee.rate_per_hour * hours
            else:
                salary = employee.salary_scale.amount if employee.salary_scale else 0
    else:
        form = SalaryForm()

    return render(request, 'employee_salary.html', {'form': form, 'salary': salary, 'employee': employee})
