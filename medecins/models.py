from django.db import models
from comptes.models import User


class Doctor(models.Model):
    CHOIX_SPECIALITE = [
        ('generaliste', 'Généraliste'),
        ('cardiologue', 'Cardiologue'),
        ('dermatologue', 'Dermatologue'),
        ('pediatre', 'Pédiatre'),
        ('psychiatre', 'Psychiatre'),
        ('radiologue', 'Radiologue'),
        ('chirurgien', 'Chirurgien'),
        ('ophtalmologue', 'Ophtalmologue'),
        ('orlo', 'Oto-rhino-laryngologie (ORL)'),
        ('endocrinologue', 'Endocrinologue'),
        ('Gastro-entérologie', 'Gastro-entérologue'),
        ('Néphrologie', 'Néphrologue'),
        ('Neurologie', 'Neurologue'),
        ('Oncologie', 'Oncologue'),
        ('Pneumologie', 'Pneumologue'),
        ('Rhumatologie', 'Rhumatologue'),
        ('gastroenterologue', 'Gastro-entérologue'),
        ('Urologie', 'Urologue'),
       
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    specialite = models.CharField(
        max_length=100,
        choices=CHOIX_SPECIALITE
    )

    numero_licence = models.CharField(
        max_length=50
    )

    numero_telephone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    adresse_cabinet = models.TextField(
        max_length=200,
        blank=True,
        null=True
    )

    photo_profil = models.ImageField(
        upload_to='doctors/photos/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Dr {self.user.get_full_name()}"
