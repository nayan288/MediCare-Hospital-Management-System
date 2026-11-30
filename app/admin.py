from django.contrib import admin
from .models import (
    Department,
    Doctor,
    Patient,
    Appointment,
    Prescription,
    Medicine,
    Payment,
    MedicalRecord,
    Staff,
    Room
)

admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)
admin.site.register(Prescription)
admin.site.register(Medicine)
admin.site.register(Payment)
admin.site.register(MedicalRecord)
admin.site.register(Staff)
admin.site.register(Room)