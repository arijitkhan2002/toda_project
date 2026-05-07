from django.shortcuts import render
from .models import Doctor, Patient, Appointment

def dashboard_page(request):
    data = {
        "doctors": Doctor.objects.count(),
        "patients": Patient.objects.count(),
        "appointments": Appointment.objects.count(),
    }
    return render(request, "dashboard.html", data)
