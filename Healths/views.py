from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from .serializers import *



class Doctor_view(APIView):
    
    def get(self, request, id = None):
        
        if id == None:
            doctor_data =DoctorDetails.objects.all()
            doctor_information = Doctor_serailizer( doctor_data, many = True).data
            return Response(doctor_information)
        else:
            doct = DoctorDetails.objects.get(id = id)
            doct_info = Doctor_serailizer( doct).data
            return Response( doct_info)
            
            
            
    
    def post(self, request):
        doctor = Doctor_serailizer(data = request.data)
        
        if doctor.is_valid():
            doctor.save()
            return Response("Doctor Details Added")
        
        else:
            return Response(doctor.errors)
        
    def patch(self, request, id):
        
        all_doctor = DoctorDetails.objects.get(id = id)
        information = Doctor_serailizer(all_doctor, data = request.data)
        
        if information.is_valid():
            information.save()
            return Response("Doctor Details Update")
        else:
            return Response(information.errors)
    
    def put(self, request, id):
        
        all_doctor = DoctorDetails.objects.get(id = id)
        information = Doctor_serailizer(all_doctor, data = request.data, partial = True)
        
        if information.is_valid():
            information.save()
            return Response("Doctor Details Update")
        else:
            return Response(information.errors)
        
    def delete(self, request, id):
        
        doctor_r = DoctorDetails.objects.get(id = id)
        doctor_r.delete()
        return Response("Doctor Details Delted")
    
class Patient_view(APIView):
    
    def get (self, request, id=None):
        if id == None:
              all_patient = Patient.objects.all()
              patient_data = Patient_serializer( all_patient, many=True).data
              return Response( patient_data)
        else :
            patient = Patient.objects.get(id = id)
            patient_data =Patient_serializer( patient).data
            return Response(patient_data)
        
    def post(self, request):
         new_patient = Patient_serializer(data=request.data)
         if new_patient.is_valid():
             new_patient.save()
             return Response("New Patient Added")
         else:
             return Response(new_patient.errors)
         
    def patch(self, request, id):
        patient_data = Patient.objects.get(id = id)
        update_patient = Patient_serializer(patient_data, data =request.data)
        if update_patient.is_valid():
            update_patient.save()
            return Response("Patient updated")
        else:
            return Response(update_patient.errors)
    def delete(self, request, id):
        patient_id = Patient.objects.get(id = id)
        patient_id.delete()
        return Response("Doctor data deleted")
    
class Appointment_view(APIView):
    def get(self, request, id=None):  
        if id == None:
            appointments = Appointment.objects.all()
            serializer = Appointment_serializer(  appointments, many=True).data
            return Response( serializer)
        
        else:
            appoint =Appointment.objects.get(id = id)
            appoint_data =Appointment_serializer( appoint).data
            return Response(appoint_data)
        
    def post(self, request):
            serializer = Appointment_serializer (data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response ("New Appointment Added")
            else:
                return Response(serializer.errors) 
            
    def patch(self, request, id):
        pdata = Appointment.objects.get(id = id)
        next_data = Appointment_serializer(pdata, data=request.data, partial=True)
        if next_data.is_valid():
            next_data.save()
            return Response("Updated Successfully")
        else:
            return Response(next_data.errors) 
    
    def delete(self, request, id):
        appoint_id =Appointment.objects.get(id = id)
        appoint_id.delete()
        return Response("Appointment data deleted")

        
    
    
    
        

        
            
            
    
        
        
        
        
        
        
        
        
        
        
        
        
        
       
        
        
        