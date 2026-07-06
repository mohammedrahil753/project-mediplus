from urllib import request

from django.shortcuts import render,redirect
from .models import user,doctors
from frontend.models import contact, Appointment

# Create your views here.
def register(request):
    if request.method =="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        if user.objects.filter(name=name).exists():
         return render(request,"register.html",{"error":'username already exicts'})
        user.objects.create(
         name=name,
         email=email,
         password=password
    )
        return render(request,"login.html",{'msg':'succsesfully registerd'})
    return render(request,"register.html")
def login(request):
   #  if request.method =="POST":
   #      name=request.POST.get('name')
   #      password=request.POST.get('password')
      #   data = user.objects.filter(name=name,password=password).first()
      #   if data is None:
      #      return render(request,'login.html',{'error':'name or email already exits'})
      #   return render(request,'dashboard.html',{'users':data})
      #  return render(request,'login.html')
      if request.method =="POST":
         name=request.POST.get('name')
         password=request.POST.get('password')
         try:
            users=user.objects.get(name=name,password=password)
            request.session['user_id']=users.id
            request.session['user_name']=users.name
            request.session['user_email']=users.email
            return redirect('dashboard')
         except user.DoesNotExist:
            return render(request,'login.html',{'error':'Invalid username or password'})
      return render(request,'login.html') 
def logout(request): 
   request.session.flush()
   return redirect('login')
def dashboard(request):
   if 'user_id' not in request.session:
      return redirect('login')
   users=request.session.get('user_name')
   return render(request,'dashboard.html',{'user':users})
def docters(request):
   if 'user_id' not in request.session:
      return redirect('login')
   if request.method =="POST":
      name=request.POST.get('name')
      specialization=request.POST.get('specialization')
      phone=request.POST.get('phone')
      email=request.POST.get('email')
      address=request.POST.get('address')
      availabledateandtime=request.POST.get('availabledateandtime')
      biography=request.POST.get('biography')
      education=request.POST.get('education')
      image=request.FILES.get('image')
      doctors.objects.create(
         name=name,
         specialization=specialization,
         phone=phone,
         email=email,
         address=address,
         availabledateandtime=availabledateandtime,
         biography=biography,
         education=education,
         image=image
      )
   return render(request,"doctersdetails.html")
def doctorslist(request):
   if 'user_id' not in request.session:
      return redirect('login')
   docterslist=doctors.objects.all().order_by('-id')
   return render(request,'doctorlist.html',{'docterslist':docterslist}) 
def doctorsedit(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   doctorsedit=doctors.objects.get(id=id)
   if request.method =="POST":
      doctorsedit.name=request.POST.get('name')
      doctorsedit.specialization=request.POST.get('specialization')
      doctorsedit.phone=request.POST.get('phone')
      doctorsedit.email=request.POST.get('email')
      doctorsedit.address=request.POST.get('address')
      doctorsedit.availabledateandtime=request.POST.get('availabledateandtime')
      doctorsedit.biography=request.POST.get('biography')
      doctorsedit.education=request.POST.get('education')
      doctorsedit.image=request.FILES.get('image')
      doctorsedit.save()
      return redirect('docterslist')
   return render(request,"doctorsedit.html",{'doctorsedit':doctorsedit})
def doctorsdelete(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   doctorsdelete=doctors.objects.get(id=id)
   doctorsdelete.delete()
   return redirect('docterslist')
def doctorsfulldetails(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   full=doctors.objects.get(id=id)
   return render(request,"doctorsfulldetails.html",{'full':full})
def appointment(request):
   if 'user_id' not in request.session:
      return redirect('login')
   appointments = Appointment.objects.all().order_by('-id')
   return render(request, "appointment.html", {'appoinment': appointments})
def enqurries(request):
   if 'user_id' not in request.session:
      return redirect('login')
   enquries=contact.objects.all().order_by('-id')
   return render(request,"enquries.html",{'enquries':enquries})