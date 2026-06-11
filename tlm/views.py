
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from medecins.models import Doctor
from patients.models import Patient
from consultations.models import Consultation
from rendez_vous.models import RendezVous
from django.utils import timezone

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from patients.models import Patient
from medecins.models import Doctor
from rendez_vous.models import RendezVous
from consultations.models import Consultation


@login_required(login_url='login')
def dashboard(request):
    user = request.user
    specialty = None

    if hasattr(user, 'doctor'):
        specialty = user.doctor.specialite

    today = timezone.now()
    current_week = today.isocalendar()[1]
    current_year = today.year

    context = {
        'nombre_patients': Patient.objects.count(),
        'nombre_medecins': Doctor.objects.count(),
        'nombre_rendez_vous': RendezVous.objects.count(),
        'nombre_consultations': Consultation.objects.count(),

        # ✅ Rendez-vous de la semaine du médecin connecté
        'nombre_rendez_vous_semaine': RendezVous.objects.filter(
            date_rendez_vous__week=current_week,
            date_rendez_vous__year=current_year,
            medecin__user=user
        ).count(),

        'user_full_name': user.get_full_name() or user.first_name or user.username,
        'user_specialty': specialty or (user.role.title() if hasattr(user, 'role') else ''),
        'user_role': user.role if hasattr(user, 'role') else '',
    }

    return render(request, 'dashboard.html', context)