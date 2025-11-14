from django.db import models


# class SampleTable(models.Model):
    
#     name = models.CharField(max_length=50)
#     age = models.IntegerField(default=0)
    
#     def __str__(self):
#         return self.name


class DoctorDetails(models.Model):
    
    name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=100)
    room = models.CharField(max_length=50)
    
class Patient(models.Model):
     name = models.CharField(max_length=100)
     age = models.IntegerField()
     gender = models.CharField(max_length=10)
     contact = models.CharField(max_length=50)
    
    
class Appointment(models.Model):
    doctor_reference = models.ForeignKey(DoctorDetails, on_delete=models.CASCADE)
    patient_reference = models.ForeignKey(Patient, on_delete=models.CASCADE)
    reason = models.CharField(max_length=50)
    
    

    


    
    

    
    
    
    
