from django.contrib import admin

# Register your models here.

from .models import Patient, AntecedentFamilial
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('user', 'matricule', 'date_naissance', 'sexe', 'groupe_sanguin')
    search_fields = ('user__first_name', 'user__last_name', 'matricule', 'user__email')

@admin.register(AntecedentFamilial)
class AntecedentFamilialAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    search_fields = ('nom',)