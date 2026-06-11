from django.contrib import admin
from .models import RendezVous


@admin.register(RendezVous)
class RendezVousAdmin(admin.ModelAdmin):

    list_display = (
        'patient',
        'medecin',
        'date_rendez_vous',
        'statut',
    )

    list_filter = (
        'statut',
        'medecin',
    )

    search_fields = (
        'patient__user__first_name',
        'patient__user__last_name',
    )