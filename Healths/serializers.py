from rest_framework.serializers import ModelSerializer
from .models import *

class Doctor_serailizer(ModelSerializer):
    
    class Meta:
        
        model = DoctorDetails
        fields = '__all__'
        
class Patient_serializer(ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
        
class Appointment_serializer(ModelSerializer):
    class Meta:
        model = Appointment
        fileds = '__all__'