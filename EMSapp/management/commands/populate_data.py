from django.core.management.base import BaseCommand
from EMSapp.models import *
from datetime import date

class Command(BaseCommand):
    help = 'Populate database with sample Uganda-based data'

    def handle(self, *args, **options):
        # Departments
        departments = [
            Department(department_name='Human Resources', Head_Of_Department='Alice Nakato'),
            Department(department_name='Finance', Head_Of_Department='John Mukasa'),
            Department(department_name='Information Technology', Head_Of_Department='Peter Okello'),
            Department(department_name='Marketing', Head_Of_Department='Sarah Kizza'),
            Department(department_name='Operations', Head_Of_Department='David Ssebuufu'),
            Department(department_name='Academic Affairs', Head_Of_Department='Grace Namukasa'),
            Department(department_name='Student Services', Head_Of_Department='Michael Lubega'),
            Department(department_name='Administration', Head_Of_Department='Florence Nambooze'),
            Department(department_name='Library', Head_Of_Department='Joseph Ssali'),
            Department(department_name='Sports', Head_Of_Department='Rebecca Nakato'),
        ]
        Department.objects.bulk_create(departments)

        # Positions
        positions = [
            Position(position='SL', job_title='Senior Lecturer', job_description='Teaching and research'),
            Position(position='L', job_title='Lecturer', job_description='Teaching undergraduate courses'),
            Position(position='AL', job_title='Assistant Lecturer', job_description='Assisting in teaching'),
            Position(position='TA', job_title='Teaching Assistant', job_description='Supporting teaching activities'),
            Position(position='ACC', job_title='Accountant', job_description='Financial management'),
            Position(position='ITS', job_title='IT Specialist', job_description='IT support and development'),
            Position(position='MM', job_title='Marketing Manager', job_description='Marketing and promotion'),
            Position(position='OM', job_title='Operations Manager', job_description='Operations management'),
            Position(position='HRM', job_title='HR Manager', job_description='Human resources management'),
            Position(position='LIB', job_title='Librarian', job_description='Library management'),
        ]
        Position.objects.bulk_create(positions)

        # Salary Scales
        salary_scales = [
            Salaryscale(salary_scale_level='Level 1', amount=2000000),
            Salaryscale(salary_scale_level='Level 2', amount=2500000),
            Salaryscale(salary_scale_level='Level 3', amount=3000000),
            Salaryscale(salary_scale_level='Level 4', amount=3500000),
            Salaryscale(salary_scale_level='Level 5', amount=4000000),
            Salaryscale(salary_scale_level='Level 6', amount=4500000),
            Salaryscale(salary_scale_level='Level 7', amount=5000000),
            Salaryscale(salary_scale_level='Level 8', amount=5500000),
            Salaryscale(salary_scale_level='Level 9', amount=6000000),
            Salaryscale(salary_scale_level='Level 10', amount=6500000),
        ]
        Salaryscale.objects.bulk_create(salary_scales)

        # Taxes
        taxes = [
            Taxes(tax_type='PAYE', tax_rate=30.00),
            Taxes(tax_type='NSSF', tax_rate=5.00),
            Taxes(tax_type='Local Service Tax', tax_rate=2.00),
            Taxes(tax_type='Graduated Tax', tax_rate=25.00),
            Taxes(tax_type='Corporate Tax', tax_rate=30.00),
            Taxes(tax_type='Value Added Tax', tax_rate=18.00),
            Taxes(tax_type='Excise Duty', tax_rate=20.00),
            Taxes(tax_type='Stamp Duty', tax_rate=1.00),
            Taxes(tax_type='Property Tax', tax_rate=1.50),
            Taxes(tax_type='Road Tax', tax_rate=0.50),
        ]
        Taxes.objects.bulk_create(taxes)

        # Deductions
        deductions = [
            Deductions(deduction_type='Loan Repayment', deduction_amount=200000.00),
            Deductions(deduction_type='Union Fee', deduction_amount=50000.00),
            Deductions(deduction_type='Medical Insurance', deduction_amount=100000.00),
            Deductions(deduction_type='Pension Contribution', deduction_amount=150000.00),
            Deductions(deduction_type='Staff Welfare', deduction_amount=30000.00),
            Deductions(deduction_type='Cooperative Savings', deduction_amount=80000.00),
            Deductions(deduction_type='Overdraft Repayment', deduction_amount=120000.00),
            Deductions(deduction_type='Car Loan', deduction_amount=250000.00),
            Deductions(deduction_type='House Loan', deduction_amount=300000.00),
            Deductions(deduction_type='Education Loan', deduction_amount=180000.00),
        ]
        Deductions.objects.bulk_create(deductions)

        # Allowances
        allowances = [
            Allowances(allowance_type='Transport Allowance', allowance_amount=200000.00),
            Allowances(allowance_type='Housing Allowance', allowance_amount=500000.00),
            Allowances(allowance_type='Medical Allowance', allowance_amount=150000.00),
            Allowances(allowance_type='Food Allowance', allowance_amount=100000.00),
            Allowances(allowance_type='Overtime Allowance', allowance_amount=50000.00),
            Allowances(allowance_type='Responsibility Allowance', allowance_amount=300000.00),
            Allowances(allowance_type='Entertainment Allowance', allowance_amount=200000.00),
            Allowances(allowance_type='Telephone Allowance', allowance_amount=80000.00),
            Allowances(allowance_type='Book Allowance', allowance_amount=100000.00),
            Allowances(allowance_type='Research Allowance', allowance_amount=250000.00),
        ]
        Allowances.objects.bulk_create(allowances)

        # Get created objects
        dept_hr = Department.objects.get(department_name='Human Resources')
        dept_finance = Department.objects.get(department_name='Finance')
        dept_it = Department.objects.get(department_name='Information Technology')
        dept_marketing = Department.objects.get(department_name='Marketing')
        dept_ops = Department.objects.get(department_name='Operations')
        dept_academic = Department.objects.get(department_name='Academic Affairs')
        dept_student = Department.objects.get(department_name='Student Services')
        dept_admin = Department.objects.get(department_name='Administration')
        dept_library = Department.objects.get(department_name='Library')
        dept_sports = Department.objects.get(department_name='Sports')

        pos_sl = Position.objects.get(position='SL')
        pos_l = Position.objects.get(position='L')
        pos_al = Position.objects.get(position='AL')
        pos_acc = Position.objects.get(position='ACC')
        pos_its = Position.objects.get(position='ITS')
        pos_mm = Position.objects.get(position='MM')
        pos_om = Position.objects.get(position='OM')
        pos_hrm = Position.objects.get(position='HRM')
        pos_lib = Position.objects.get(position='LIB')
        pos_ta = Position.objects.get(position='TA')

        sal_1 = Salaryscale.objects.get(salary_scale_level='Level 1')
        sal_2 = Salaryscale.objects.get(salary_scale_level='Level 2')
        sal_3 = Salaryscale.objects.get(salary_scale_level='Level 3')
        sal_4 = Salaryscale.objects.get(salary_scale_level='Level 4')
        sal_5 = Salaryscale.objects.get(salary_scale_level='Level 5')
        sal_6 = Salaryscale.objects.get(salary_scale_level='Level 6')
        sal_7 = Salaryscale.objects.get(salary_scale_level='Level 7')
        sal_8 = Salaryscale.objects.get(salary_scale_level='Level 8')
        sal_9 = Salaryscale.objects.get(salary_scale_level='Level 9')
        sal_10 = Salaryscale.objects.get(salary_scale_level='Level 10')

        # Employees
        employees = [
            Employee(first_name='Musa', last_name='Okello', date_of_birth=date(1985, 5, 15), gender='M', contact_number='0771234567', email_address='musa.okello@example.com', address='Kampala, Uganda', department=dept_academic, position=pos_sl, salary_scale=sal_7, date_hired=date(2010, 1, 1), employee_status='A', employee_type='F', marital_status='M', rate_per_hour=50000.00, hours_worked=160.00),
            Employee(first_name='Nakato', last_name='Sarah', date_of_birth=date(1990, 8, 22), gender='F', contact_number='0772345678', email_address='nakato.sarah@example.com', address='Jinja, Uganda', department=dept_finance, position=pos_acc, salary_scale=sal_5, date_hired=date(2012, 3, 15), employee_status='A', employee_type='F', marital_status='S', rate_per_hour=40000.00, hours_worked=160.00),
            Employee(first_name='Ssali', last_name='Joseph', date_of_birth=date(1982, 12, 10), gender='M', contact_number='0773456789', email_address='ssali.joseph@example.com', address='Entebbe, Uganda', department=dept_it, position=pos_its, salary_scale=sal_6, date_hired=date(2008, 7, 20), employee_status='A', employee_type='F', marital_status='M', rate_per_hour=45000.00, hours_worked=160.00),
            Employee(first_name='Kizza', last_name='Rebecca', date_of_birth=date(1995, 3, 8), gender='F', contact_number='0774567890', email_address='kizza.rebecca@example.com', address='Mbarara, Uganda', department=dept_marketing, position=pos_mm, salary_scale=sal_4, date_hired=date(2015, 9, 1), employee_status='A', employee_type='F', marital_status='S', rate_per_hour=35000.00, hours_worked=160.00),
            Employee(first_name='Lubega', last_name='Michael', date_of_birth=date(1988, 11, 30), gender='M', contact_number='0775678901', email_address='lubega.michael@example.com', address='Gulu, Uganda', department=dept_ops, position=pos_om, salary_scale=sal_6, date_hired=date(2011, 5, 10), employee_status='A', employee_type='F', marital_status='M', rate_per_hour=45000.00, hours_worked=160.00),
            Employee(first_name='Namukasa', last_name='Grace', date_of_birth=date(1992, 6, 18), gender='F', contact_number='0776789012', email_address='namukasa.grace@example.com', address='Masaka, Uganda', department=dept_academic, position=pos_l, salary_scale=sal_5, date_hired=date(2014, 2, 14), employee_status='A', employee_type='P', marital_status='M', rate_per_hour=40000.00, hours_worked=120.00),
            Employee(first_name='Ssebuufu', last_name='David', date_of_birth=date(1980, 9, 25), gender='M', contact_number='0777890123', email_address='ssebuufu.david@example.com', address='Lira, Uganda', department=dept_admin, position=pos_hrm, salary_scale=sal_8, date_hired=date(2005, 11, 5), employee_status='A', employee_type='F', marital_status='M', rate_per_hour=55000.00, hours_worked=160.00),
            Employee(first_name='Nambooze', last_name='Florence', date_of_birth=date(1998, 1, 12), gender='F', contact_number='0778901234', email_address='nambooze.florence@example.com', address='Mbale, Uganda', department=dept_student, position=pos_ta, salary_scale=sal_2, date_hired=date(2018, 8, 20), employee_status='A', employee_type='P', marital_status='S', rate_per_hour=25000.00, hours_worked=100.00),
            Employee(first_name='Mukasa', last_name='John', date_of_birth=date(1987, 4, 7), gender='M', contact_number='0779012345', email_address='mukasa.john@example.com', address='Arua, Uganda', department=dept_library, position=pos_lib, salary_scale=sal_4, date_hired=date(2013, 6, 30), employee_status='A', employee_type='F', marital_status='M', rate_per_hour=35000.00, hours_worked=160.00),
            Employee(first_name='Nakato', last_name='Alice', date_of_birth=date(1993, 10, 3), gender='F', contact_number='0770123456', email_address='nakato.alice@example.com', address='Fort Portal, Uganda', department=dept_sports, position=pos_al, salary_scale=sal_3, date_hired=date(2016, 12, 1), employee_status='A', employee_type='C', marital_status='S', rate_per_hour=30000.00, hours_worked=80.00),
        ]
        Employee.objects.bulk_create(employees)

        # Assign allowances, taxes, deductions to employees
        emp1.allowances.add(all1, all2)
        emp1.taxes.add(tax1)
        emp1.deductions.add(ded1)

        emp2.allowances.add(all2)
        emp2.taxes.add(tax2)
        emp2.deductions.add(ded2)

        emp3.allowances.add(all1)
        emp3.taxes.add(tax1)
        emp3.deductions.add(ded1)

        emp4.allowances.add(all2)
        emp4.taxes.add(tax2)
        emp4.deductions.add(ded2)

        emp5.allowances.add(all1, all2)
        emp5.taxes.add(tax1)
        emp5.deductions.add(ded1)

        emp6.allowances.add(all2)
        emp6.taxes.add(tax2)
        emp6.deductions.add(ded2)

        emp7.allowances.add(all1)
        emp7.taxes.add(tax1)
        emp7.deductions.add(ded1)

        emp8.allowances.add(all2)
        emp8.taxes.add(tax2)
        emp8.deductions.add(ded2)

        emp9.allowances.add(all1, all2)
        emp9.taxes.add(tax1)
        emp9.deductions.add(ded1)

        emp10.allowances.add(all2)
        emp10.taxes.add(tax2)
        emp10.deductions.add(ded2)

        # Get created employees
        emp1 = Employee.objects.get(first_name='Musa')
        emp2 = Employee.objects.get(first_name='Nakato')
        emp3 = Employee.objects.get(first_name='Ssali')
        emp4 = Employee.objects.get(first_name='Kizza')
        emp5 = Employee.objects.get(first_name='Lubega')
        emp6 = Employee.objects.get(first_name='Namukasa')
        emp7 = Employee.objects.get(first_name='Ssebuufu')
        emp8 = Employee.objects.get(first_name='Nambooze')
        emp9 = Employee.objects.get(first_name='Mukasa')
        emp10 = Employee.objects.get(first_name='Nakato', last_name='Alice')

        # Add preferred allowances and taxes
        # All employees except part-time get transport, housing, medical, food allowances
        allowances_list = [Allowances.objects.get(allowance_type='Transport Allowance'), 
                          Allowances.objects.get(allowance_type='Housing Allowance'), 
                          Allowances.objects.get(allowance_type='Medical Allowance'), 
                          Allowances.objects.get(allowance_type='Food Allowance')]
        taxes_list = [Taxes.objects.get(tax_type='PAYE'), Taxes.objects.get(tax_type='NSSF')]

        for emp in [emp1, emp2, emp3, emp4, emp5, emp7, emp9, emp10]:  # Full-time, contract
            emp.preferred_allowances.add(*allowances_list)
            emp.preferred_taxes.add(*taxes_list)

        # Part-time don't get allowances
        for emp in [emp6, emp8]:  # Part-time
            emp.preferred_taxes.add(*taxes_list)

        # Payrolls
        payrolls = [
            Payroll(payroll_date=date(2023, 11, 30), payroll_year=2023, payroll_month='November'),
            Payroll(payroll_date=date(2023, 10, 31), payroll_year=2023, payroll_month='October'),
            Payroll(payroll_date=date(2023, 9, 30), payroll_year=2023, payroll_month='September'),
            Payroll(payroll_date=date(2023, 8, 31), payroll_year=2023, payroll_month='August'),
            Payroll(payroll_date=date(2023, 7, 31), payroll_year=2023, payroll_month='July'),
            Payroll(payroll_date=date(2023, 6, 30), payroll_year=2023, payroll_month='June'),
            Payroll(payroll_date=date(2023, 5, 31), payroll_year=2023, payroll_month='May'),
            Payroll(payroll_date=date(2023, 4, 30), payroll_year=2023, payroll_month='April'),
            Payroll(payroll_date=date(2023, 3, 31), payroll_year=2023, payroll_month='March'),
            Payroll(payroll_date=date(2023, 2, 28), payroll_year=2023, payroll_month='February'),
        ]
        Payroll.objects.bulk_create(payrolls)

        # Get created objects
        pay1 = Payroll.objects.get(payroll_month='November')
        pay2 = Payroll.objects.get(payroll_month='October')

        # Payslips
        payslips = [
            Payslip(employee=emp1, payroll=pay1, basic_salary=5000000.00, allowance=emp1.preferred_allowances.first(), deduction=emp1.deduction, tax=emp1.preferred_taxes.first(), net_salary=4500000.00, payment_date=date(2023, 12, 1)),
            Payslip(employee=emp2, payroll=pay1, basic_salary=4000000.00, allowance=emp2.preferred_allowances.first(), deduction=emp2.deduction, tax=emp2.preferred_taxes.first(), net_salary=3800000.00, payment_date=date(2023, 12, 1)),
        ]
        Payslip.objects.bulk_create(payslips)

        self.stdout.write(self.style.SUCCESS('Successfully populated database with Uganda-based sample data'))