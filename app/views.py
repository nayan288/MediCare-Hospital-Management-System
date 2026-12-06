from django.shortcuts import render, redirect
from .models import (
    Doctor, Patient, Department,
    Appointment, Prescription, Payment
)

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError, PermissionDenied    
from django.db import transaction, IntegrityError
from django.utils import timezone
from django.views.decorators.http import require_POST


# ==================================================
# ADMIN SIDE VIEWS
# ==================================================


# Home

def home(request):
    return redirect('dashboard')


# Dashboard

@login_required
def dashboard(request):

    if not request.user.is_superuser:
        return redirect('user_home')

    context = {
        'doctor_count': Doctor.objects.count(),
        'patient_count': Patient.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'department_count': Department.objects.count()
    }

    return render(request, 'dashboard.html', context)


# Doctor Details

@login_required
def doctors(request):

    doctor_data = Doctor.objects.all()

    return render(request, 'doctors.html', {
        'doctors': doctor_data
    })


# Patient Details

@login_required
def patients(request):

    if not request.user.is_superuser:
        raise PermissionDenied

    patient_data = Patient.objects.all()

    return render(request, 'patients.html', {
        'patients': patient_data
    })


# Appointment Details

@login_required
def appointments(request):

    if request.user.is_superuser:

        appointment_data = Appointment.objects.all()

    elif Doctor.objects.filter(user=request.user).exists():

        appointment_data = Appointment.objects.filter(
            doctor__user=request.user
        )

    else:

        appointment_data = Appointment.objects.filter(
            patient__user=request.user
        )

    return render(request, 'appointments.html', {
        'appointments': appointment_data
    })


# Registration

def register(request):

    return redirect('user_register')


# Admin Login

def login(request):

    if request.user.is_authenticated:

        if request.user.is_superuser:
            return redirect('dashboard')

        return redirect('user_home')

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_superuser:

                auth_login(request, user)

                return redirect('dashboard')

            else:

                return render(request, 'login.html', {
                    'error': 'Only administrators can login here'
                })

        else:

            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# Admin Logout

@login_required
@require_POST
def logout(request):

    auth_logout(request)

    return redirect('login')


# ==================================================
# USER SIDE VIEWS
# ==================================================


# User Home Page

def user_home(request):

    return render(request, 'user/home.html')


# About Page

def user_about(request):

    return render(request, 'user/about.html')


# Contact Page

def user_contact(request):

    return render(request, 'user/contact.html')


# Display Doctors

def user_doctors(request):

    doctor_data = Doctor.objects.all()

    return render(request, 'user/doctors.html', {
        'doctors': doctor_data
    })


# Display Departments

def user_departments(request):

    department_data = Department.objects.all()

    return render(request, 'user/departments.html', {
        'departments': department_data
    })


# User Registration

def user_register(request):

    if request.user.is_authenticated:
        return redirect('user_profile')

    if request.method == "POST":

        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone')
        date_of_birth = request.POST.get('date_of_birth')
        gender = request.POST.get('gender')
        blood_group = request.POST.get('blood_group')
        address = request.POST.get('address')
        emergency_contact = request.POST.get('emergency_contact')
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Check Required Fields

        if not all([
            first_name, last_name, username,
            email, phone, date_of_birth,
            gender, blood_group, address,
            emergency_contact, password,
            confirm_password
        ]):

            return render(request, 'user/register.html', {
                'error': 'Please fill all fields'
            })

        # Check Username

        if User.objects.filter(username=username).exists():

            return render(request, 'user/register.html', {
                'error': 'Username already exists'
            })

        # Check Email

        if User.objects.filter(email__iexact=email).exists():

            return render(request, 'user/register.html', {
                'error': 'Email already exists'
            })

        # Check Password

        if password != confirm_password:

            return render(request, 'user/register.html', {
                'error': 'Passwords do not match'
            })

        try:

            with transaction.atomic():

                # Create User

                user = User(
                    first_name=first_name,
                    last_name=last_name,
                    username=username,
                    email=email
                )

                user.full_clean(exclude=['password'])

                validate_password(password, user)

                user.set_password(password)

                user.save()

                # Create Patient

                patient = Patient(
                    user=user,
                    phone=phone,
                    date_of_birth=date_of_birth,
                    gender=gender,
                    blood_group=blood_group,
                    address=address,
                    emergency_contact=emergency_contact
                )

                patient.full_clean()

                if patient.date_of_birth > timezone.localdate():
                    raise ValidationError(
                        'Date of birth cannot be in the future'
                    )

                patient.save()

        except ValidationError as e:

            return render(request, 'user/register.html', {
                'error': ' '.join(e.messages)
            })

        except IntegrityError:

            return render(request, 'user/register.html', {
                'error': 'Unable to create account. Check your details.'
            })

        return redirect('user_login')

    return render(request, 'user/register.html')


# User Login

def user_login(request):

    if request.user.is_authenticated:
        return redirect('user_profile')

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if Patient.objects.filter(user=user).exists():

                auth_login(request, user)

                return redirect('user_profile')

            else:

                return render(request, 'user/login.html', {
                    'error': 'This is not a patient account'
                })

        else:

            return render(request, 'user/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'user/login.html')


# User Logout

@login_required(login_url='user_login')
@require_POST
def user_logout(request):

    auth_logout(request)

    return redirect('user_login')


# User Profile

@login_required(login_url='user_login')
def user_profile(request):

    patient_data = Patient.objects.filter(
        user=request.user
    ).first()

    return render(request, 'user/profile.html', {
        'patient': patient_data
    })


# Book Appointment

@login_required(login_url='user_login')
def book_appointment(request):

    patient = Patient.objects.filter(
        user=request.user
    ).first()

    if patient is None:
        return render(request, 'user/patient_required.html')

    doctor_data = Doctor.objects.filter(
        availability=True
    )

    context = {
        'doctors': doctor_data,
        'today': timezone.localdate()
    }

    try:
        context['selected_doctor'] = int(
            request.GET.get('doctor', '')
        )
    except (ValueError, TypeError):
        context['selected_doctor'] = None

    if request.method == "POST":

        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')

        try:

            doctor = doctor_data.filter(
                pk=doctor_id
            ).first()

            if doctor is None:

                context['error'] = 'Doctor is not available'

                return render(
                    request,
                    'user/book_appointment.html',
                    context
                )

            appointment = Appointment(
                patient=patient,
                doctor=doctor,
                appointment_date=date,
                appointment_time=time,
                status='Pending'
            )

            appointment.full_clean()

            if appointment.appointment_date < timezone.localdate():

                context['error'] = 'Please select a valid date'

            elif (
                appointment.appointment_date == timezone.localdate()
                and appointment.appointment_time <= timezone.localtime().time()
            ):

                context['error'] = 'Please select a future time'

            elif Appointment.objects.filter(
                doctor=doctor,
                appointment_date=appointment.appointment_date,
                appointment_time=appointment.appointment_time
            ).exclude(status__iexact='Cancelled').exists():

                context['error'] = 'This time slot is already booked'

            else:

                appointment.save()

                return redirect('my_appointments')

        except (ValidationError, ValueError, TypeError):

            context['error'] = 'Please enter valid appointment details'

        except IntegrityError:

            context['error'] = 'Unable to book this appointment'

    return render(
        request,
        'user/book_appointment.html',
        context
    )

# My Appointments

@login_required(login_url='user_login')
def my_appointments(request):

    appointment_data = Appointment.objects.filter(
        patient__user=request.user
    ).order_by('-appointment_date', '-appointment_time')

    return render(request, 'user/my_appointments.html', {
        'appointments': appointment_data
    })


# My Prescriptions

@login_required(login_url='user_login')
def my_prescriptions(request):

    prescription_data = Prescription.objects.filter(
        appointment__patient__user=request.user
    ).order_by('-prescription_date')

    return render(request, 'user/my_prescriptions.html', {
        'prescriptions': prescription_data
    })


# My Payments

@login_required(login_url='user_login')
def my_payments(request):

    payment_data = Payment.objects.filter(
        patient__user=request.user
    ).order_by('-payment_date')

    return render(request, 'user/my_payments.html', {
        'payments': payment_data
    })