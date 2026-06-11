from django import forms

from comptes.models import User

from .models import DossierMedical, Patient


class PatientUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
        }


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['date_naissance', 'sexe', 'groupe_sanguin', 'adresse', 'photo_profil']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'sexe': forms.Select(attrs={'class': 'form-control'}),
            'groupe_sanguin': forms.Select(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'photo_profil': forms.FileInput(attrs={'class': 'form-control'}),
        }


class DossierMedicalForm(forms.ModelForm):
    class Meta:
        model = DossierMedical
        exclude = ['patient'] 
        widgets = {

            'allergies': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'antecedents_medicaux': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'antecedents_chirurgicaux': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'antecedents_familiaux': forms.CheckboxSelectMultiple(),
            'traitements_en_cours': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            
        }

