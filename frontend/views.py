from datetime import datetime
 
from django.shortcuts import redirect, render
from django.http import JsonResponse
from backend.models import doctors
from .models import contact, Appointment
 
# Create your views here.
def contacts(request):
   if request.method =="POST":
      name=request.POST.get('name')
      email=request.POST.get('email')
      phone=request.POST.get('phone')
      subject=request.POST.get('subject')
      message=request.POST.get('message')
      contact.objects.create(
         name=name,
         email=email,
         phone=phone,
         subject=subject,
         message=message
      ) 
   return render(request,"frontend/contact.html")
 
def index(request):
   return render(request,"frontend/index.html")
 
def blog_single(request):
   return render(request,"frontend/blog-single.html")
 
def doctorss(request):
   doctor=doctors.objects.all()
   return render(request,"frontend/doctors.html",{'doctor':doctor})
 
def servieces(request):
   return render(request,"frontend/servieces.html")
 
def get_doctors_by_specialization(request):
    """
    AJAX endpoint: returns a JSON list of doctors for a given specialization.
    Call via GET /appoinment/doctors/?specialization=Cardiology
    Add this to urls.py:
        path('appoinment/doctors/', views.get_doctors_by_specialization, name='get_doctors'),
    """
    specialization = request.GET.get('specialization', '')
    if specialization:
        doctor_list = doctors.objects.filter(specialization=specialization).values('id', 'name')
    else:
        doctor_list = doctors.objects.values('id', 'name')
    return JsonResponse({'doctors': list(doctor_list)})
 
def appoinment(request):
    specializations = doctors.objects.values_list('specialization', flat=True).distinct()
    name = email = phone = message = date = ""
    selected_doctor = None
    selected_specialization = None
    # Show ALL doctors by default on GET so the dropdown is never empty
    doctors_list = doctors.objects.all()
    success = False
    error = None
 
    if request.method == "POST":
        # Always read all form fields to preserve them across submits
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        message = request.POST.get('message', '')
        date = request.POST.get('date', '')
        selected_specialization = request.POST.get('specialization', '')
        selected_doctor_raw = request.POST.get('doctor', '')
 
        # Filter doctors by specialization if one is selected, else show all
        if selected_specialization:
            doctors_list = doctors.objects.filter(specialization=selected_specialization)
        else:
            doctors_list = doctors.objects.all()
 
        # Cast selected_doctor to int for correct template comparison
        if selected_doctor_raw:
            try:
                selected_doctor = int(selected_doctor_raw)
            except ValueError:
                selected_doctor = None
 
        is_filter_only = request.POST.get('filter_only') == '1'
 
        # Book appointment only when the user clicked "Book An Appointment"
        if not is_filter_only:
            if not selected_specialization:
                error = "Please select a specialization."
            elif not selected_doctor:
                error = "Please select a doctor."
            elif not date:
                error = "Please select a date."
            else:
                try:
                    appointment_date = datetime.strptime(date, '%Y-%m-%d')
                    Appointment.objects.create(
                        name=name,
                        email=email,
                        phone=phone,
                        doctor=doctors.objects.get(id=selected_doctor),
                        date=appointment_date,
                        message=message
                    )
                    return redirect("appoinment")
                except doctors.DoesNotExist:
                    error = "Selected doctor does not exist."
                except ValueError:
                    error = "Invalid date format."
 
    context = {
        'specializations': specializations,
        'doctors': doctors_list,
        'selected_specialization': selected_specialization,
        'selected_doctor': selected_doctor,
        'name': name,
        'email': email,
        'phone': phone,
        'message': message,
        'date': date,
        'error': error,
    }
    return render(request, "frontend/appoinment.html", context)
 