from django.forms import ModelForm
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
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
    allowances = forms.ModelMultipleChoiceField(
        queryset=Allowances.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Allowances"
    )
    taxes = forms.ModelMultipleChoiceField(
        queryset=Taxes.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Taxes"
    )
    deductions = forms.ModelMultipleChoiceField(
        queryset=Deductions.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Deductions"
    )

    class Meta:
        model = Employee
        fields = '__all__'
        exclude = ['total_salary']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'date_hired': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        employee_type = cleaned_data.get('employee_type')
        hours_worked = cleaned_data.get('hours_worked')
        if employee_type == 'P' and not hours_worked:
            raise forms.ValidationError("Hours worked is required for part-time employees")
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=commit)
        if commit:
            instance.total_salary = instance.calculate_salary()
            instance.save()
        return instance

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
        exclude = ['net_salary']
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



class UserForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    is_staff = forms.BooleanField(required=False, label="Is Staff (Admin)")

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2', 'is_staff')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.is_staff = self.cleaned_data['is_staff']
        if commit:
            user.save()
        return user


class SalaryForm(forms.Form):
    employee = forms.ModelChoiceField(queryset=Employee.objects.all(), label="Employee")
    hours_worked = forms.DecimalField(max_digits=10, decimal_places=2)

