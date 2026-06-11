from django.urls import path
from .views import DossierMedicalCreateView, DossierMedicalDeleteView, DossierMedicalDetailView, DossierMedicalListView, DossierMedicalUpdateView, PatientListView

app_name = 'patients'

urlpatterns = [
    path('', PatientListView.as_view(), name='list'),
    path('search/', PatientListView.as_view(), name='search'),
    path('liste_dossiers/', DossierMedicalListView.as_view(), name='list_dossiers'),
    path('ajouter/', DossierMedicalCreateView.as_view(), name='create'),
    path('<int:pk>/', DossierMedicalDetailView.as_view(), name='detail'),
    path('<int:pk>/modifier/', DossierMedicalUpdateView.as_view(), name='update'),
    path('<int:pk>/supprimer/', DossierMedicalDeleteView.as_view(), name='delete'),
]