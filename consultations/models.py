from django.db import models
from patients.models import Patient
from medecins.models import Doctor
from rendez_vous.models import RendezVous


class Consultation(models.Model):

    rendez_vous = models.OneToOneField(
        RendezVous,
        on_delete=models.CASCADE,
        related_name='consultation',
        null=True,
        blank=True
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    medecin = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    temperature = models.FloatField(blank=True, null=True)
    poids = models.FloatField(blank=True, null=True)
    tension_arterielle = models.CharField(max_length=20, blank=True, null=True)
    frequence_cardiaque = models.IntegerField(
        blank=True,
        null=True
          )
    diagnostic = models.TextField(
        blank=True,
          null=True
    )

    traitement = models.TextField(
        blank=True,
        null=True
    )

    observations = models.TextField(
        blank=True,
        null=True
    )

    date_consultation = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        if self.rendez_vous:
            return f"Consultation liée à {self.rendez_vous}"
        return f"Consultation de {self.patient}"

    class Meta:
        verbose_name = "Consultation"
        verbose_name_plural = "Consultations"

class TypeExamen(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom
    
class Examen(models.Model):
    consultation = models.ForeignKey(
        Consultation,
        on_delete=models.CASCADE,
        related_name='examens'
    )

    type_examen = models.ForeignKey(
        TypeExamen,
        on_delete=models.PROTECT
    )

    resultat = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.type_examen.nom} - {self.consultation.patient}"
    
class Ordonnance(models.Model):
    consultation = models.ForeignKey(
        Consultation,
        on_delete=models.CASCADE,
        related_name='ordonnances'
    )

    medicament = models.CharField(max_length=255)

    posologie = models.CharField(max_length=255)

    duree = models.CharField(max_length=255)
    date_prescription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ordonnance pour {self.consultation.patient}"       