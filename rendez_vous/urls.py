from django.urls import path

from . import views

app_name = 'rendez_vous'

urlpatterns = [
    path('', views.RendezVousListView.as_view(), name='list'),
    path('create/', views.RendezVousCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.RendezVousUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.RendezVousDeleteView.as_view(), name='delete'),
    path('<int:pk>/', views.RendezVousDetailView.as_view(), name='detail'),
]
