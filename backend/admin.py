from django.contrib import admin
from .models import user,doctors
from frontend.models import Appointment, contact
# Register
admin.site.register(user)
admin.site.register(doctors)
admin.site.register(contact)
admin.site.register(Appointment)