from django.forms import ModelForm
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from EMSapp.models import *
from .models import Employee


class DepartmentForm(ModelForm):
    class Meta:
        model = Department
        fields = '__all__'
        

class PositionForm(ModelForm):
    class Meta:
        model = Position
        fields = '__all__'

class SalaryscaleForm(ModelForm):
    class Meta:
        model = Salaryscale
        fields = '__all__'  

class TaxesForm(ModelForm):
    class Meta:
        model = Taxes
        fields = '__all__' 

class DeductionsForm(ModelForm):
    class Meta:
        model = Deductions
        fields = '__all__' 
                            
class AllowancesForm(ModelForm):
    class Meta:
        model = Allowances
        fields = '__all__'


class EmployeeForm(ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        exclude = ['total_salary']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'date_hired': forms.DateInput(attrs={'type': 'date'}),
        }

class PayrollForm(ModelForm):
    class Meta:
        model = Payroll
        fields = '__all__'
        widgets = {
            'payroll_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
            

        }

class PayslipForm(ModelForm):
    class Meta:
        model = Payslip
        fields = '__all__'
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
        }



class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username',
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password',
        })
    )

    def __init__(self, *args, **kwargs):
        super(LoginForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'POST'
        self.helper.add_input(Submit('login', 'Log in', css_class='btn btn-default'))



class SalaryForm(forms.Form):
    employee = forms.ModelChoiceField(queryset=Employee.objects.all(), label="Employee")
    hours_worked = forms.DecimalField(max_digits=10, decimal_places=2)

