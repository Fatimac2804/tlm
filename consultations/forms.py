from django import forms

from .models import Consultation, Examen, Ordonnance


class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = [
            'patient',
            'medecin',
            'temperature',
            'poids',
            'tension_arterielle',
            'frequence_cardiaque',
            'diagnostic',
            'traitement',
            'observations',
        ]
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'medecin': forms.Select(attrs={'class': 'form-control'}),
            'temperature': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'poids': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'tension_arterielle': forms.TextInput(attrs={'class': 'form-control'}),
            'frequence_cardiaque': forms.NumberInput(attrs={'class': 'form-control'}),
            'diagnostic': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'traitement': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class ExamenCreateForm(forms.ModelForm):
    class Meta:
        model = Examen
        fields = ['type_examen']
        widgets = {
            'type_examen': forms.Select(attrs={'class': 'form-control'}),
        }


class ExamenForm(forms.ModelForm):
    class Meta:
        model = Examen
        fields = ['type_examen', 'resultat']
        widgets = {
            'type_examen': forms.Select(attrs={'class': 'form-control'}),
            'resultat': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class OrdonnanceForm(forms.ModelForm):
    class Meta:
        model = Ordonnance
        fields = ['medicament', 'posologie', 'duree']
        widgets = {
            'medicament': forms.TextInput(attrs={'class': 'form-control'}),
            'posologie': forms.TextInput(attrs={'class': 'form-control'}),
            'duree': forms.TextInput(attrs={'class': 'form-control'}),
        }
