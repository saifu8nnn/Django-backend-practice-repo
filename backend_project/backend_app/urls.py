from django.urls import path
from .import views

urlpatterns=[
    path('',views.landingpage,name='landing page'),
    path('contact/',views.contactpage,name="contactus"),
]