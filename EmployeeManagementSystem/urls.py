"""
URL configuration for EmployeeManagementSystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include,re_path    
from EMSapp.views import *
from django.contrib.auth.models import User


urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', index_view, name = 'index_page'),
    path('', login_view, name='login_page'),
    path('add_user/', add_user_view, name='add_user_page'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('employee_list',employee_list_view,name =  'employee_list_page'),
    path('add_department',add_department_view, name ='add_department_page'),
    path('add_position',add_position_view,name = 'add_position_page'),
    path('add_salaryscale',add_salaryscale_view, name = 'add_salaryscale_page'),
    path('add_taxes',add_taxes_view, name = 'add_taxes_page'),
    path('add_deductions',add_deductions_view, name = 'add_deductions_page'),
    path('add_allowances',add_allowances_view, name = 'add_allowances_page'),
    path('add_payroll',add_payroll_view, name = 'add_payroll_page'),
    path('add_payslip',add_payslip_view, name = 'add_payslip_page'),
    path('add_employee', add_employee_view, name='add_employee_page'),
    path('edit_allowances/<int:allowances_id>/',edit_allowances_view, name="edit_allowances"),
    path('edit_deductions/<int:deductions_id>/',edit_deductions_view, name="edit_deductions"),
    path('edit_department/<int:department_id>/',edit_department_view, name="edit_department"),
    path('edit_employee/<int:employee_id>/',edit_employee_view, name="edit_employee"),
    path('edit_payroll/<int:payroll_id>/',edit_payroll_view, name="edit_payroll"),
    path('edit_payslip/<int:payslip_id>/',edit_payslip_view, name="edit_payslip"),
    path('edit_position/<int:position_id>/',edit_position_view, name="edit_position"),
    path('edit_salaryscale/<int:salaryscale_id>/',edit_salaryscale_view, name="edit_salaryscale"),
    path('edit_taxes/<int:taxes_id>/',edit_taxes_view, name="edit_taxes"),
    path('delete_allowances/<int:allowances_id>/',delete_allowances_view, name="delete_allowances"),
    path ('delete_deductions/<int:deductions_id>/',delete_deductions_view, name="delete_deductions"),
    path('delete_department/<int:department_id>/',delete_department_view, name="delete_department"),
    path('delete_employee/<int:employee_id>/',delete_employee_view, name="delete_employee"),
    path('delete_payroll/<int:payroll_id>/',delete_payroll_view, name="delete_payroll"),
    path('delete_payslip/<int:payslip_id>/',delete_payslip_view, name="delete_payslip"),
    path('delete_position/<int:position_id>/',delete_position_view, name="delete_position"),
    path('delete_salaryscale/<int:salaryscale_id>/',delete_salaryscale_view, name="delete_salaryscale"),
    path('delete_taxes/<int:taxes_id>/',delete_taxes_view, name="delete_taxes"),
    path('calculate_salary/', calculate_employee_salary, name='calculate_salary'),
    path('generate_payslip/', generate_payslip_view, name='generate_payslip'),
    path('generate_payroll/', generate_payroll_view, name='generate_payroll'),
    path('print_payslips/', print_payslips_view, name='print_payslips'),
    path('print_payslip/<int:payslip_id>/', print_individual_payslip_view, name='print_individual_payslip'),
    path('get_employee_basic_salary/', get_employee_basic_salary, name='get_employee_basic_salary'),
    path('delete_payroll/<int:payroll_id>/', delete_payroll_view, name='delete_payroll'),
    path('view_payroll/<int:payroll_id>/', view_payroll_view, name='view_payroll'),
    path('edit_user/<int:user_id>/', edit_user_view, name='edit_user'),
    path('delete_user/<int:user_id>/', delete_user_view, name='delete_user'),
]