from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.forms import inlineformset_factory
from django.http import Http404
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from medecins.models import Doctor
from patients.models import Patient
from rendez_vous.models import RendezVous

from .forms import ConsultationForm, ExamenCreateForm, ExamenForm, OrdonnanceForm
from .models import Consultation, Examen, Ordonnance


def user_can_access_consultation(user, consultation):
    if user.is_superuser or user.is_staff or user.role == 'admin':
        return True

    if user.role in ('doctor', 'medecin'):
        doctor = getattr(user, 'doctor', None)
        return doctor == consultation.medecin

    if user.role == 'patient':
        patient = getattr(user, 'patient', None)
        return patient == consultation.patient

    return False


class ConsultationListView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Consultation
    template_name = 'consultations/consultation_list.html'
    context_object_name = 'consultations'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related('patient__user', 'medecin__user', 'rendez_vous').order_by('-date_consultation')
        user = self.request.user

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                return queryset.filter(medecin=doctor)
            return queryset.none()

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                return queryset.filter(patient=patient)
            return queryset.none()

        return queryset

class ConsultationCreateView(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Consultation
    form_class = ConsultationForm
    template_name = 'consultations/consultation_form.html'
    success_url = reverse_lazy('consultations:list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user = self.request.user

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                form.fields['patient'].queryset = Patient.objects.filter(pk=patient.pk)
                form.fields['patient'].initial = patient
                form.fields['patient'].widget = forms.HiddenInput()

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                form.fields['medecin'].queryset = Doctor.objects.filter(pk=doctor.pk)
                form.fields['medecin'].initial = doctor
                form.fields['medecin'].widget = forms.HiddenInput()

        return form

    def form_valid(self, form):
        user = self.request.user
        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                form.instance.patient = patient

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                form.instance.medecin = doctor

        return super().form_valid(form)

class ConsultationFromRendezVousView(ConsultationCreateView):
    def dispatch(self, request, *args, **kwargs):
        self.rendezvous = RendezVous.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['rendezvous_pk']).first()
        if not self.rendezvous:
            raise Http404("Rendez-vous introuvable.")

        user = request.user
        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if not doctor or doctor != self.rendezvous.medecin:
                raise Http404()
        elif user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if not patient or patient != self.rendezvous.patient:
                raise Http404()
        else:
            raise Http404()

        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['patient'].queryset = Patient.objects.filter(pk=self.rendezvous.patient.pk)
        form.fields['patient'].initial = self.rendezvous.patient
        form.fields['patient'].widget = forms.HiddenInput()

        form.fields['medecin'].queryset = Doctor.objects.filter(pk=self.rendezvous.medecin.pk)
        form.fields['medecin'].initial = self.rendezvous.medecin
        form.fields['medecin'].widget = forms.HiddenInput()

        return form

    def form_valid(self, form):
        form.instance.rendez_vous = self.rendezvous
        form.instance.patient = self.rendezvous.patient
        form.instance.medecin = self.rendezvous.medecin
        if self.rendezvous.statut != 'confirme':
            self.rendezvous.statut = 'Confirmé'
            self.rendezvous.save(update_fields=['statut'])
        return super().form_valid(form)


class ExamenCreateView(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Examen
    form_class = ExamenCreateForm
    template_name = 'consultations/examen_form.html'
    success_url = reverse_lazy('consultations:list')

    def dispatch(self, request, *args, **kwargs):
        self.consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not self.consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(request.user, self.consultation):
            raise Http404()

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.consultation = self.consultation
        return super().form_valid(form)


class ExamenListView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Examen
    template_name = 'consultations/examen_list.html'
    context_object_name = 'examens'

    def get_queryset(self):
        consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(self.request.user, consultation):
            raise Http404()

        return super().get_queryset().filter(consultation=consultation)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['consultation'] = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        return context


class ExamenUpdateView(LoginRequiredMixin, UpdateView):
    login_url = 'login'
    model = Examen
    form_class = ExamenForm
    template_name = 'consultations/examen_form.html'
    success_url = reverse_lazy('consultations:list')

    def get_queryset(self):
        consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(self.request.user, consultation):
            raise Http404()

        return Examen.objects.filter(consultation=consultation)


class OrdonnanceCreateView(LoginRequiredMixin, TemplateView):
    login_url = 'login'
    template_name = 'consultations/ordonnance_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not self.consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(request.user, self.consultation):
            raise Http404()

        return super().dispatch(request, *args, **kwargs)

    def get_formset(self, data=None):
        OrdonnanceFormSet = inlineformset_factory(
            Consultation,
            Ordonnance,
            form=OrdonnanceForm,
            fields=['medicament', 'posologie', 'duree'],
            extra=3,
            can_delete=False,
        )
        return OrdonnanceFormSet(data, instance=self.consultation, queryset=Ordonnance.objects.none())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['formset'] = kwargs.get('formset', self.get_formset())
        context['consultation'] = self.consultation
        return context

    def post(self, request, *args, **kwargs):
        formset = self.get_formset(request.POST)
        if formset.is_valid():
            formset.save()
            return redirect('consultations:ordonnance_list', consultation_pk=self.consultation.pk)
        return self.render_to_response(self.get_context_data(formset=formset))


class OrdonnanceListView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Ordonnance
    template_name = 'consultations/ordonnance_list.html'
    context_object_name = 'ordonnances'

    def get_queryset(self):
        self.consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not self.consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(self.request.user, self.consultation):
            raise Http404()

        return super().get_queryset().filter(consultation=self.consultation)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['consultation'] = self.consultation
        return context


class OrdonnanceUpdateView(LoginRequiredMixin, UpdateView):
    login_url = 'login'
    model = Ordonnance
    form_class = OrdonnanceForm
    template_name = 'consultations/ordonnance_form.html'

    def get_queryset(self):
        self.consultation = Consultation.objects.select_related('patient__user', 'medecin__user').filter(pk=self.kwargs['consultation_pk']).first()
        if not self.consultation:
            raise Http404("Consultation introuvable.")

        if not user_can_access_consultation(self.request.user, self.consultation):
            raise Http404()

        return Ordonnance.objects.filter(consultation=self.consultation)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['consultation'] = self.consultation
        return context

    def get_success_url(self):
        return reverse_lazy('consultations:ordonnance_list', kwargs={'consultation_pk': self.consultation.pk})

class ConsultationDetailView(LoginRequiredMixin, DetailView):
    login_url = 'login'
    model = Consultation
    template_name = 'consultations/consultation_detail.html'
    context_object_name = 'consultation'

    def get_queryset(self):
        queryset = super().get_queryset().select_related('patient__user', 'medecin__user', 'rendez_vous')
        user = self.request.user

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                return queryset.filter(medecin=doctor)
            return queryset.none()

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                return queryset.filter(patient=patient)
            return queryset.none()

        return queryset


class ConsultationUpdateView(LoginRequiredMixin, UpdateView):
    login_url = 'login'
    model = Consultation
    form_class = ConsultationForm
    template_name = 'consultations/consultation_form.html'
    success_url = reverse_lazy('consultations:list')

    def get_queryset(self):
        queryset = super().get_queryset().select_related('patient__user', 'medecin__user', 'rendez_vous')
        user = self.request.user

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                return queryset.filter(medecin=doctor)
            return queryset.none()

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                return queryset.filter(patient=patient)
            return queryset.none()

        return queryset

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user = self.request.user

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                form.fields['patient'].queryset = Patient.objects.filter(pk=patient.pk)
                form.fields['patient'].initial = patient
                form.fields['patient'].widget = forms.HiddenInput()

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                form.fields['medecin'].queryset = Doctor.objects.filter(pk=doctor.pk)
                form.fields['medecin'].initial = doctor
                form.fields['medecin'].widget = forms.HiddenInput()

        return form

    def form_valid(self, form):
        user = self.request.user
        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                form.instance.patient = patient

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                form.instance.medecin = doctor

        return super().form_valid(form)


class ConsultationDeleteView(LoginRequiredMixin, DeleteView):
    login_url = 'login'
    model = Consultation
    template_name = 'consultations/consultation_confirm_delete.html'
    success_url = reverse_lazy('consultations:list')

    def get_queryset(self):
        queryset = super().get_queryset().select_related('patient__user', 'medecin__user', 'rendez_vous')
        user = self.request.user

        if user.role in ('doctor', 'medecin'):
            doctor = getattr(user, 'doctor', None)
            if doctor:
                return queryset.filter(medecin=doctor)
            return queryset.none()

        if user.role == 'patient':
            patient = getattr(user, 'patient', None)
            if patient:
                return queryset.filter(patient=patient)
            return queryset.none()

        return queryset
