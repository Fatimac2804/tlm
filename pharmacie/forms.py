
from django import forms

import pharmacie


class pharmacieForm(forms.ModelForm):
    class Meta:
        model = pharmacie
        fields = '__all__'
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
        }