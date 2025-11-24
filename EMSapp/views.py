from urllib import request
from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from EMSapp.forms import DepartmentForm, PositionForm, SalaryscaleForm, TaxesForm, DeductionsForm, AllowancesForm, EmployeeForm, PayrollForm, PayslipForm,LoginForm, UserForm
from .models import Department, Position, Salaryscale, Taxes, Deductions, Allowances, Employee, Payroll, Payslip
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .forms import EmployeeForm, SalaryForm
from datetime import date
from django.db.models import Sum


@login_required
def index_view(request):
    # Analytics data
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(employee_status='A').count()
    total_departments = Department.objects.count()
    total_payrolls = Payroll.objects.count()
    total_payslips = Payslip.objects.count()

    # Gender analysis
    male_count = Employee.objects.filter(gender='M').count()
    female_count = Employee.objects.filter(gender='F').count()
    other_count = Employee.objects.filter(gender='O').count()

    # Current month payslips
    from datetime import date
    current_month = date.today().month
    current_year = date.today().year
    current_month_payslips = Payslip.objects.filter(
        payroll__payroll_month__icontains=date.today().strftime('%B'),
        payroll__payroll_year=current_year
    ).count()

    # Total salary expenditure (sum of all net salaries)
    total_expenditure = Payslip.objects.aggregate(total=Sum('net_salary'))['total'] or 0

    # Recent payslips
    recent_payslips = Payslip.objects.select_related('employee', 'payroll').order_by('-id')[:5]

    context = {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'total_departments': total_departments,
        'total_payrolls': total_payrolls,
        'total_payslips': total_payslips,
        'current_month_payslips': current_month_payslips,
        'total_expenditure': total_expenditure,
        'recent_payslips': recent_payslips,
        'male_count': male_count,
        'female_count': female_count,
        'other_count': other_count,
    }
    return render(request, 'index3.html', context)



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
               payslip = payslip_form.save(commit=False)
               # Calculate basic salary based on employee type
               if payslip.employee.employee_type == 'P' and payslip.employee.rate_per_hour and payslip.employee.hours_worked:
                    payslip.basic_salary = payslip.employee.rate_per_hour * payslip.employee.hours_worked
               else:
                    payslip.basic_salary = payslip.employee.salary_scale.amount if payslip.employee.salary_scale else 0

               # Calculate using employee's current allowances, taxes, deductions
               allowance_amount = sum(a.allowance_amount for a in payslip.employee.allowances.all())
               gross_pay = payslip.basic_salary + allowance_amount
               tax_amount = sum((t.tax_rate / 100 * gross_pay) for t in payslip.employee.taxes.all())
               deduction_amount = sum(d.deduction_amount for d in payslip.employee.deductions.all())

               # Calculate net_salary
               payslip.net_salary = gross_pay - tax_amount - deduction_amount

               payslip.save()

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

@login_required
def delete_payroll_view(request, payroll_id):
    payroll = Payroll.objects.get(id=payroll_id)
    payroll.delete()
    messages.success(request, "Payroll and all associated payslips deleted successfully")
    return redirect('generate_payroll')

@login_required
def view_payroll_view(request, payroll_id):
    payroll = Payroll.objects.get(id=payroll_id)
    payslips = Payslip.objects.filter(payroll=payroll)

    payslip_data = []
    total_basic = 0
    total_allowances = 0
    total_taxes = 0
    total_deductions = 0
    total_net = 0

    for p in payslips:
        total_allowance = sum(a.allowance_amount for a in p.employee.allowances.all())
        gross_pay = p.basic_salary + total_allowance
        total_tax = sum((t.tax_rate / 100 * gross_pay) for t in p.employee.taxes.all())
        total_deduction = sum(d.deduction_amount for d in p.employee.deductions.all())
        net_pay = gross_pay - total_tax - total_deduction

        payslip_data.append({
            'payslip': p,
            'total_allowance': total_allowance,
            'total_tax': total_tax,
            'total_deduction': total_deduction,
            'gross_pay': gross_pay,
            'net_pay': net_pay,
        })

        total_basic += p.basic_salary
        total_allowances += total_allowance
        total_taxes += total_tax
        total_deductions += total_deduction
        total_net += net_pay

    context = {
        'payroll': payroll,
        'payslip_data': payslip_data,
        'summary': {
            'total_employees': len(payslips),
            'total_basic': total_basic,
            'total_allowances': total_allowances,
            'total_taxes': total_taxes,
            'total_deductions': total_deductions,
            'total_net': total_net,
        }
    }
    return render(request, 'generate_payroll.html', context)

@user_passes_test(lambda u: u.is_superuser)
def add_user_view(request):
      message = ""
      if request.method == "POST":
           user_form = UserForm(request.POST)
           if user_form.is_valid():
                user_form.save()
                messages.success(request, "User created successfully")
                return redirect('add_user_page')
           else:
                messages.error(request, "Form has errors")

      else:
                user_form = UserForm()

      users = User.objects.all()

      context = {
           "form" : user_form,
           "users" : users,
              }

      return render(request, "add_user.html", context)

@user_passes_test(lambda u: u.is_superuser)
def edit_user_view(request, user_id):
    user = User.objects.get(id=user_id)
    if request.method == "POST":
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "User updated successfully")
            return redirect('add_user_page')
    else:
        form = UserForm(instance=user)
    context = {
        "form": form,
        "user": user,
    }
    return render(request, "edit_user.html", context)

@user_passes_test(lambda u: u.is_superuser)
def delete_user_view(request, user_id):
    user = User.objects.get(id=user_id)
    user.delete()
    messages.success(request, "User deleted successfully")
    return redirect('add_user_page')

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
@login_required
def generate_payslip_view(request):
    if request.method == "POST":
        employee_id = request.POST.get('employee')
        payroll_id = request.POST.get('payroll')
        employee = Employee.objects.get(id=employee_id)
        payroll = Payroll.objects.get(id=payroll_id)

        if Payslip.objects.filter(employee=employee, payroll=payroll).exists():
            messages.error(request, "Payslip already exists for this employee and payroll")
            return redirect('generate_payslip')

        # Calculate basic salary based on employee type
        if employee.employee_type == 'P' and employee.rate_per_hour and employee.hours_worked:
             basic_salary = employee.rate_per_hour * employee.hours_worked
        else:
             basic_salary = employee.salary_scale.amount if employee.salary_scale else 0
        allowance_amount = sum(a.allowance_amount for a in employee.allowances.all())
        gross_pay = basic_salary + allowance_amount
        tax_amount = sum((t.tax_rate / 100 * gross_pay) for t in employee.taxes.all())
        deduction_amount = sum(d.deduction_amount for d in employee.deductions.all())
        net_salary = gross_pay - tax_amount - deduction_amount

        payslip = Payslip.objects.create(
            employee=employee,
            payroll=payroll,
            basic_salary=basic_salary,
            net_salary=net_salary,
            payment_date=payroll.payroll_date
        )

        messages.success(request, f"Payslip generated for {employee}")
        return redirect('generate_payslip')

    employees = Employee.objects.all()
    payrolls = Payroll.objects.all()
    payslips = Payslip.objects.all().order_by('-id')[:10]  # Show latest 10
    payslip_data = []
    for payslip in payslips:
        total_allowance = sum(a.allowance_amount for a in payslip.employee.allowances.all())
        gross_pay = payslip.basic_salary + total_allowance
        payslip_data.append({
            'payslip': payslip,
            'gross_pay': gross_pay,
        })
    context = {
        'employees': employees,
        'payrolls': payrolls,
        'payslip_data': payslip_data,
    }
    return render(request, 'generate_payslip.html', context)

@login_required
def generate_payroll_view(request):
    if request.method == "POST":
        payroll_month = request.POST.get('payroll_month')
        payroll_year = request.POST.get('payroll_year')

        # Check if payroll already exists
        if Payroll.objects.filter(payroll_month=payroll_month, payroll_year=payroll_year).exists():
            messages.error(request, "Payroll already exists for this period")
            return redirect('generate_payroll')

        # Create payroll
        payroll = Payroll.objects.create(
            payroll_date=date.today(),
            payroll_year=payroll_year,
            payroll_month=payroll_month
        )

        # Get active employees
        employees = Employee.objects.filter(employee_status='A')
        generated_payslips = []

        total_basic = 0
        total_allowances = 0
        total_taxes = 0
        total_deductions = 0
        total_net = 0

        for employee in employees:
            if Payslip.objects.filter(employee=employee, payroll=payroll).exists():
                continue  # Skip if already exists

            # Calculate basic salary based on employee type
            if employee.employee_type == 'P' and employee.rate_per_hour and employee.hours_worked:
                basic_salary = employee.rate_per_hour * employee.hours_worked
            else:
                basic_salary = employee.salary_scale.amount if employee.salary_scale else 0
            allowance_amount = sum(a.allowance_amount for a in employee.allowances.all())
            gross_pay = basic_salary + allowance_amount
            tax_amount = sum((t.tax_rate / 100 * gross_pay) for t in employee.taxes.all())
            deduction_amount = sum(d.deduction_amount for d in employee.deductions.all())
            net_salary = gross_pay - tax_amount - deduction_amount

            payslip = Payslip.objects.create(
                employee=employee,
                payroll=payroll,
                basic_salary=basic_salary,
                net_salary=net_salary,
                payment_date=payroll.payroll_date
            )

            generated_payslips.append(payslip)

            total_basic += basic_salary
            total_allowances += allowance_amount
            total_taxes += tax_amount
            total_deductions += deduction_amount
            total_net += net_salary

        messages.success(request, f"Payroll generated for {len(generated_payslips)} employees")

        context = {
            'payroll': payroll,
            'generated_payslips': generated_payslips,
            'summary': {
                'total_employees': len(generated_payslips),
                'total_basic': total_basic,
                'total_allowances': total_allowances,
                'total_taxes': total_taxes,
                'total_deductions': total_deductions,
                'total_net': total_net,
            }
        }
        return render(request, 'generate_payroll.html', context)

    context = {
        'months': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
        'current_year': date.today().year,
        'payrolls': Payroll.objects.all().order_by('-payroll_date'),
    }
    return render(request, 'generate_payroll.html', context)

@login_required
def print_payslips_view(request):
    payslips_data = []
    for payslip in Payslip.objects.all().order_by('-id'):
        total_allowance = sum(a.allowance_amount for a in payslip.employee.allowances.all())
        gross_pay = payslip.basic_salary + total_allowance
        total_tax = sum((t.tax_rate / 100 * gross_pay) for t in payslip.employee.taxes.all())
        total_deduction = sum(d.deduction_amount for d in payslip.employee.deductions.all())
        calculated_net = gross_pay - total_tax - total_deduction
        payslips_data.append({
            'payslip': payslip,
            'total_allowance': total_allowance,
            'gross_pay': gross_pay,
            'total_tax': total_tax,
            'total_deduction': total_deduction,
            'calculated_net': calculated_net,
        })
    context = {
        'payslips_data': payslips_data,
    }
    return render(request, 'print_payslips.html', context)

@login_required
def print_individual_payslip_view(request, payslip_id):
    payslip = Payslip.objects.get(id=payslip_id)
    total_allowances = sum(a.allowance_amount for a in payslip.employee.allowances.all())
    gross_pay = payslip.basic_salary + total_allowances
    tax_amounts = [{'tax': t, 'amount': (t.tax_rate / 100 * gross_pay)} for t in payslip.employee.taxes.all()]
    total_taxes = sum(tax_item['amount'] for tax_item in tax_amounts)
    total_deductions = sum(d.deduction_amount for d in payslip.employee.deductions.all())
    calculated_net = gross_pay - total_taxes - total_deductions
    context = {
        'payslip': payslip,
        'tax_amounts': tax_amounts,
        'total_allowances': total_allowances,
        'gross_pay': gross_pay,
        'total_taxes': total_taxes,
        'total_deductions': total_deductions,
        'calculated_net': calculated_net,
    }
    return render(request, 'print_individual_payslip.html', context)


from django.http import JsonResponse

@login_required
def get_employee_basic_salary(request):
    employee_id = request.GET.get('employee_id')
    try:
        employee = Employee.objects.get(id=employee_id)
        if employee.employee_type == 'P' and employee.rate_per_hour and employee.hours_worked:
            basic_salary = employee.rate_per_hour * employee.hours_worked
        else:
            basic_salary = employee.salary_scale.amount if employee.salary_scale else 0
        return JsonResponse({'basic_salary': basic_salary})
    except Employee.DoesNotExist:
        return JsonResponse({'error': 'Employee not found'}, status=404)
