from datetime import datetime

from django.shortcuts import redirect, render
from backend. models import doctors
from .models import contact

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
def appoinment(request):
   return render(request,"frontend/appoinment.html")
def doctorss(request):
   doctor=doctors.objects.all()
   return render(request,"frontend/doctors.html",{'doctor':doctor})
def servieces(request):
   return render(request,"frontend/servieces.html")
def Appoinment(request):
    specailization=doctors.objects.values_list('specialization', flat=True).distinct()
    name=email=phone=message=date=""
    selected_doctor=None
    selected_specialization=None
    doctor=doctors.objects.none()
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        message=request.POST.get('message')
        date=request.POST.get('date')
        selected_specialization=request.POST.get('specialization')
        if selected_specialization:
            doctor=doctors.objects.filter(specialization=selected_specialization)
        selected_doctor=request.POST.get('doctor')
        if selected_doctor and date:
            Appoinment.objects.create(
                name=name,
                email=email,
                phone=phone,
                doctor=doctors.objects.get(id=selected_doctor),
                date=datetime.strptime(date, '%Y-%m-%dT%H:%M').date(),
                message=message
            )
            return redirect("appoinment")
        context={
            'specailization':specailization,
            'doctor':doctor,
            'selected_specialization':selected_specialization,
            'selected_doctor':selected_doctor,
            'name':name,
            'email':email,
            'phone':phone,
            'message':message,
            'date':date
        }
    return render(request, "frontend/appoinment.html", context)
