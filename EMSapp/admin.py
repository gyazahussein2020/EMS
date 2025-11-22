from django.contrib import admin

from.models import *

admin.site.register (Department),
admin.site.register(Position),
admin.site.register(Salaryscale),
admin.site.register(Taxes),
admin.site.register(Deductions),
admin.site.register(Allowances),
admin.site.register(Employee),
admin.site.register(Payroll),
admin.site.register(Payslip),


class DepartmentAdmin(admin.ModelAdmin):
     list_display=("department_id", "department_name", "Head_Of_Department")

     # admin.site.register(Department,DepartmentAdmin)

class  PositionAdmin(admin.ModelAdmin):
     list_display=("Position_id", "Job_tittle", "Job_description")

     # admin.site.register(Position,PositionAdmin)

class SalaryscaleAdmin(admin.ModelAdmin):
     list_display=("Salaryscale_id", "Salaryscale_level", "Amount")

    # admin.site.register(Salaryscale,SalaryscaleAdmin)

class Taxes(admin.ModelAdmin):
     list_display=("Tax_id","Tax_type","Tax_rate")

     #admin.site.register(Taxes,TaxesAdmin)

class Deduction(admin.ModelAdmin):
     list_display=("Deductions_id", "Deductions_type", "Amount")

    # admin.site.register(Deductions, DeductionAdmin)

class Allowance(admin.ModelAdmin):
     list_display=("Allowance_id", "allowance_type", "Amount")

    # admin.site.register(Allowance, Allowanceadmin)

class Employee(admin.ModelAdmin):
     list_display=("Employee_id", "First_name","Last_name","Gender","Date_of_Birth","Date_hired", "Department_id", "Position_id", "Address", "Email_address", "Salaryscale_id","Contact","employment_status","marital_status")

    # admin.site.register(Employee,EmployeeAdmin)

class Payroll(admin.ModelAdmin):
     list_display=("payroll_id", "Payroll_date", "Payroll_year", "Payroll_month")   

    # admin.site.register(Payroll,PayrollAdmin)

class Payslip(admin.ModelAdmin):
     list_display=("Payslip_id", "Employee_id", "Payroll_id", "Basic_salary", "Allowance_id", "Deductions_id","Tax_id","Net_salary","Payment_date")
                                 

