from django.db import models
from comptes.models import User
import uuid


def generate_matricule():
    return 'MAT' + uuid.uuid4().hex[:8].upper()


class Patient(models.Model):
    CHOIXES_SEXE = [
        ('Homme', 'Homme'),
        ('Femme', 'Femme'),
           ]
    CHOICES_GROUPE_SANGUIN = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    matricule = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
        default=generate_matricule
    )

    date_naissance = models.DateField()
    sexe = models.CharField(
        max_length=10,
        choices=CHOIXES_SEXE
    )
    groupe_sanguin = models.CharField(
        max_length=3,
        choices=CHOICES_GROUPE_SANGUIN
    )
    adresse = models.TextField()
    photo_profil = models.ImageField(
        upload_to='patients/photos/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.matricule})"



from django.db import models
from patients.models import Patient



class AntecedentFamilial(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom
    
class DossierMedical(models.Model):

    patient = models.OneToOneField(
        Patient,
        on_delete=models.CASCADE,
        related_name='dossier_medical'
    )

    allergies = models.TextField(blank=True)
    antecedents_medicaux = models.TextField(blank=True)
    antecedents_chirurgicaux = models.TextField(blank=True)
    antecedents_familiaux = models.ManyToManyField(
        AntecedentFamilial,
        blank=True
    )
    traitements_en_cours = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Dossier médical - {self.patient}"