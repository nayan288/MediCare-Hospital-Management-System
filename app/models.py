from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Department(models.Model):
    department_id = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=20)
    description = models.TextField()
    location = models.CharField(max_length=50)

    def __str__(self):
        return self.department_name

class Doctor(models.Model):
    name = models.CharField(max_length=100, default='')
    doctor_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=50)
    qualifications = models.CharField(max_length=30)
    experience = models.PositiveIntegerField()
    phone = models.CharField(max_length=10)
    consultation_fee = models.DecimalField(max_digits=9, decimal_places=2)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]
    name = models.CharField(max_length=100, default='')
    patient_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    blood_group = models.CharField(max_length= 3, choices=BLOOD_GROUP_CHOICES)
    phone = models.CharField(max_length=10)
    address = models.TextField()
    emergency_contact = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    appointment_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f'{self.patient} {self.doctor}'

class Prescription(models.Model):
    prescription_id = models.AutoField(primary_key=True)
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    diagnosis = models.TextField()
    medications = models.TextField()
    instructions = models.TextField(blank=True, null=True)
    prescription_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'Prescription {self.prescription_id}'

class Medicine(models.Model):
    medicine_id = models.AutoField(primary_key=True)
    medicine_name = models.CharField(max_length=50)
    category = models.CharField(max_length=30)
    manufacturer = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    stock_quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()

    def __str__(self):
        return self.medicine_name

class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('Cash', 'Cash'),
        ('Credit Card', 'Credit Card'),
        ('Debit Card', 'Debit Card'),
        ('UPI', 'UPI'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
    ]

    payment_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20,choices=PAYMENT_METHOD_CHOICES)
    payment_status = models.CharField(max_length=20,choices=PAYMENT_STATUS_CHOICES)
    payment_date = models.DateTimeField(auto_now_add=True)

    def _str__(self):
        return self.payment_id


class MedicalRecord(models.Model):
    record_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    diagnosis = models.TextField()
    symptoms = models.TextField()
    treatment = models.TextField()
    record_date = models.DateField(auto_now_add=True)

    def __str_(self):
        return self.record_id


class Staff(models.Model):
    staff_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    designation = models.CharField(max_length=60)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10)
    salary = models.PositiveIntegerField()
    joining_date = models.DateField()

    def __str__(self):
        return self.designation

class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ('General','General'),
        ('Private','Private'),
        ('ICU','ICU'),
        ('Emergency','Emergency')
    ]

    room_id = models.AutoField(primary_key=True)
    room_number = models.CharField(max_length=30,unique=True)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    floor_number = models.PositiveIntegerField()
    daily_charge = models.PositiveIntegerField()
    availability_status = models.BooleanField(default=True)

    def __str__(self):
        return self.room_number

    