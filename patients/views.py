from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.views.generic import ListView
from django.db.models import Q
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from .forms import PatientForm, PatientUserForm
from .models import Patient


class PatientListView(LoginRequiredMixin, ListView):
	login_url = 'login'
	model = Patient
	template_name = 'patients/patient_list.html'
	context_object_name = 'patients'
	paginate_by = 20

	def get_queryset(self):
		qs = super().get_queryset().select_related('user')
		q = self.request.GET.get('q')
		if q:
			qs = qs.filter(
				Q(user__first_name__icontains=q) |
				Q(user__last_name__icontains=q) |
				Q(matricule__icontains=q) |
				Q(user__email__icontains=q)
			)
		return qs

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['q'] = self.request.GET.get('q', '')
		return context


class PatientCreateView(LoginRequiredMixin, TemplateView):
	login_url = 'login'
	template_name = 'patients/patient_form.html'
	success_url = reverse_lazy('patients:list')

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['user_form'] = kwargs.get('user_form', PatientUserForm())
		context['patient_form'] = kwargs.get('patient_form', PatientForm())
		return context

	def post(self, request, *args, **kwargs):
		user_form = PatientUserForm(request.POST)
		patient_form = PatientForm(request.POST, request.FILES)

		if user_form.is_valid() and patient_form.is_valid():
			with transaction.atomic():
				user = user_form.save(commit=False)
				user.role = 'patient'
				user.set_unusable_password()
				user.save()

				patient = patient_form.save(commit=False)
				patient.user = user
				patient.save()

			return redirect(self.success_url)

		return self.render_to_response(self.get_context_data(
			user_form=user_form,
			patient_form=patient_form,
		))



from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from .models import DossierMedical
from .forms import DossierMedicalForm

#normalement le patient ne doit pas voir les dossiers des autres patients alors on va filtrer les dossiers pour n'afficher que celui du patient connecté et le medecin doit voir que les dossier des patients qui onr au moins une fois pris rendez vous avec lui ou faire une consultation avec lui 

class DossierMedicalListView(LoginRequiredMixin, generic.ListView):

	model = DossierMedical
	template_name = 'patients/dossier_list.html'
	context_object_name = 'dossiers'
	paginate_by = 20

	def get_queryset(self):
		if self.request.user.role == 'patient':
			return DossierMedical.objects.filter(patient__user=self.request.user)
		elif self.request.user.role == 'doctor':
			return DossierMedical.objects.filter(patient__rendezvous__medecin=self.request.user).distinct()
		else:
			return DossierMedical.objects.none()
    

class DossierMedicalCreateView(LoginRequiredMixin, generic.CreateView):
    model = DossierMedical
    form_class = DossierMedicalForm
    template_name = 'patients/dossier_form.html'
    success_url = reverse_lazy('patients:list_dossiers')

    def form_valid(self, form):
        user = self.request.user
        form.instance.patient = user.patient
        return super().form_valid(form)
	
class DossierMedicalUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = DossierMedical
    form_class = DossierMedicalForm
    template_name = 'patients/dossier_form.html'
    success_url = reverse_lazy('patients:list_dossiers')

    def get_queryset(self):
        return DossierMedical.objects.filter(
            patient=self.request.user.patient
        )

class DossierMedicalDetailView(LoginRequiredMixin, generic.DetailView):
    model = DossierMedical
    template_name = 'patients/dossier_detail.html'
    context_object_name = 'dossier'


class DossierMedicalDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = DossierMedical
    template_name = 'dossiers_medicaux/delete.html'
    success_url = reverse_lazy('dossiers_medicaux:list')