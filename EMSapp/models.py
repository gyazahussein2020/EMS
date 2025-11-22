from django.db import models
from EMSapp.constants import *
#from models import *

# Create your models here.

class Department(models.Model) :
     
     department_name = models.CharField(max_length = 50)
     Head_Of_Department = models.CharField(max_length = 50)
     def __str__(self):
          return self.department_name
     


class Position(models.Model):
    position = models.CharField(max_length=50, choices=POSITION_LEVELS)
    job_title = models.CharField(max_length=50)
    job_description = models.CharField(max_length=100)

    def __str__(self):
        return self.job_title


class Salaryscale(models.Model) :
      salary_scale_level = models.CharField(max_length = 10)
      amount = models.IntegerField()

      def __str__(self):
          return self.salary_scale_level


class Taxes(models.Model) :
     tax_type = models.CharField(max_length = 50)
     tax_rate = models.DecimalField(max_digits=5, decimal_places=2)

class Deductions(models.Model) :     
     deduction_type = models.CharField(max_length = 50)     
     deduction_amount = models.DecimalField(max_digits=10, decimal_places=2)


class Allowances(models.Model) :
     allowance_type = models.CharField(max_length = 50)
     allowance_amount = models.DecimalField(max_digits=10, decimal_places=2)

class Employee(models.Model):

      

      #employee = models.IntegerField()
      first_name = models.CharField(max_length = 50)
      last_name = models.CharField(max_length = 50)
      date_of_birth = models.DateField()
      gender = models.CharField(max_length = 10, choices= GENDER_CHOICE )
      contact_number = models.CharField(max_length = 15)
      email_address = models.EmailField()
      address = models.CharField(max_length = 100)
      department = models.ForeignKey(Department, on_delete=models.CASCADE)
      position = models.ForeignKey(Position, on_delete=models.CASCADE)
      salary_scale = models.ForeignKey(Salaryscale, on_delete=models.CASCADE)
      date_hired = models.DateField()
      employee_status = models.CharField(max_length = 20, choices = EMPLOYEE_STATUS)
      employee_type = models.CharField(max_length = 10, choices= EMPLOYEE_TYPE)
      marital_status = models.CharField(max_length = 10, choices=MARITAL_STATUS)
      rate_per_hour = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
      hours_worked = models.DecimalField(max_digits=10, decimal_places=2, default=0, null=True, blank=True)
      total_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0, null=True, blank=True)

      def __str__(self):
          return f"{self.first_name} {self.last_name}"

      def calculate_salary(self):
          if self.rate_per_hour and self.hours_worked:
              return self.rate_per_hour * self.hours_worked
          return self.salary_scale.amount if self.salary_scale else 0

      def save(self, *args, **kwargs):
          self.total_salary = self.calculate_salary()
          super().save(*args, **kwargs)
class Payroll(models.Model):
    payroll_date = models.DateField()
    payroll_year = models.IntegerField()   
    payroll_month = models.CharField(max_length=20,choices=MONTHS)


class Payslip(models.Model) :
     employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
     payroll = models.ForeignKey(Payroll, on_delete=models.CASCADE)
     basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
     allowance = models.ForeignKey(Allowances, on_delete=models.CASCADE)
     deduction = models.ForeignKey(Deductions, on_delete=models.CASCADE)
     tax = models.ForeignKey(Taxes, on_delete=models.CASCADE)
     net_salary = models.DecimalField(max_digits=10, decimal_places=2)
     payment_date = models.DateField()

