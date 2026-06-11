from django.db import models
from patients.models import Patient
from medecins.models import Doctor


class RendezVous(models.Model):

    STATUTS = [
        ('attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('termine', 'Terminé'),
        ('annule', 'Annulé'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    medecin = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    date_rendez_vous = models.DateTimeField()

    statut = models.CharField(
        max_length=20,
        choices=STATUTS,
        default='attente'
    )

    motif = models.TextField(
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.patient} - {self.date_rendez_vous}"

    class Meta:
        verbose_name = "Rendez-vous"
        verbose_name_plural = "Rendez-vous"