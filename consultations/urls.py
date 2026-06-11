from django.urls import path
from .views import (
    ConsultationCreateView,
    ConsultationFromRendezVousView,
    ConsultationListView,
    ConsultationDetailView,
    ConsultationUpdateView,
    ConsultationDeleteView,
    ExamenCreateView,
    ExamenUpdateView,
    ExamenListView,
    OrdonnanceCreateView,
    OrdonnanceListView,
    OrdonnanceUpdateView,
)

app_name = 'consultations'

urlpatterns = [
    path('', ConsultationListView.as_view(), name='list'),
    path('create/', ConsultationCreateView.as_view(), name='create'),
    path('create/rendezvous/<int:rendezvous_pk>/', ConsultationFromRendezVousView.as_view(), name='create_from_rendezvous'),
    path('<int:pk>/', ConsultationDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', ConsultationUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', ConsultationDeleteView.as_view(), name='delete'),
    path('<int:consultation_pk>/examens/create/', ExamenCreateView.as_view(), name='examen_create'),
    path('<int:consultation_pk>/examens/<int:pk>/update/', ExamenUpdateView.as_view(), name='examen_update'),
    path('<int:consultation_pk>/examens/', ExamenListView.as_view(), name='examen_list'),
    path('<int:consultation_pk>/ordonnances/create/', OrdonnanceCreateView.as_view(), name='ordonnance_create'),
    path('<int:consultation_pk>/ordonnances/', OrdonnanceListView.as_view(), name='ordonnance_list'),
    path('<int:consultation_pk>/ordonnances/<int:pk>/update/', OrdonnanceUpdateView.as_view(), name='ordonnance_update'),
    
]


