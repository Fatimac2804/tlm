from django.contrib import admin
from .models import Consultation,TypeExamen


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):

    list_display = (
        'patient',
        'medecin',
        'date_consultation',
    )

    search_fields = (
        'patient__user__first_name',
        'patient__user__last_name',
    )


@admin.register(TypeExamen)
class TypeExamenAdmin(admin.ModelAdmin):

    list_display = (
        'nom',
    )

    search_fields = (
        'nom',
    )
