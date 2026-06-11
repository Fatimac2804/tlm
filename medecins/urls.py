from django.urls import path
from .views import DoctorListView

app_name = 'medecins'

urlpatterns = [
    path('', DoctorListView.as_view(), name='list'),
]
