from django.urls import path
from . import views

app_name = "booking"

urlpatterns = [
    path("step/location/", views.step_location, name="step_location"),
    path("step/stylist/", views.step_stylist, name="step_stylist"),
    path("step/service/", views.step_service, name="step_service"),
    path("step/datetime/", views.step_datetime, name="step_datetime"),
]
