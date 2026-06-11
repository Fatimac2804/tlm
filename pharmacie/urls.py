from django.urls import path
from .views import  pharmacieListView

app_name = 'pharmacies'

urlpatterns = [
    path('', pharmacieListView.as_view(), name='list'),
]
