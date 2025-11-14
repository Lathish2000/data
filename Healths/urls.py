from django.urls import *
from .views import *

urlpatterns = [
    
    path('view/', Doctor_view.as_view()),
    path('view/<int:id>/', Doctor_view.as_view()),
    
    path('detail/', Patient_view.as_view()),
    path('detail/<int:id>/',Patient_view.as_view()),
    
    path('token/', Appointment_view.as_view()),
    path('token/<int:id>/', Appointment_view.as_view()),
   
    
    
]

