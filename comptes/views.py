from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect

from .forms import SignUpForm, ProfileUpdateForm, PatientProfileForm, DoctorProfileForm
from patients.models import Patient
from medecins.models import Doctor


class SignUpView(CreateView):
    template_name = 'signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('login')


def get_user_profiles(user):
    try:
        patient = user.patient
    except Patient.DoesNotExist:
        patient = None

    try:
        doctor = user.doctor
    except Doctor.DoesNotExist:
        doctor = None

    return patient, doctor


def is_patient(user):
    return user.role == 'patient'


def is_doctor(user):
    return user.role in ['medecin', 'doctor']


def get_profile_photo(patient, doctor):
    if patient and patient.photo_profil:
        return patient.photo_profil
    if doctor and doctor.photo_profil:
        return doctor.photo_profil
    return None


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'comptes/profile.html'
    login_url = 'login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        patient, doctor = get_user_profiles(user)

        context['user_obj'] = user
        context['patient'] = patient
        context['doctor'] = doctor
        context['is_patient'] = is_patient(user)
        context['is_doctor'] = is_doctor(user)
        context['profile_photo'] = get_profile_photo(patient, doctor)
        return context


class ProfileEditView(LoginRequiredMixin, TemplateView):
    template_name = 'comptes/profile_edit.html'
    login_url = 'login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        patient, doctor = get_user_profiles(user)

        context['user_obj'] = user
        context['form'] = ProfileUpdateForm(instance=user)
        context['patient_form'] = PatientProfileForm(instance=patient) if is_patient(user) else None
        context['doctor_form'] = DoctorProfileForm(instance=doctor) if is_doctor(user) else None
        context['is_patient'] = is_patient(user)
        context['is_doctor'] = is_doctor(user)
        return context

    def post(self, request, *args, **kwargs):
        user = request.user
        patient, doctor = get_user_profiles(user)

        user_form = ProfileUpdateForm(request.POST, instance=user)
        patient_form = PatientProfileForm(request.POST, request.FILES, instance=patient) if is_patient(user) else None
        doctor_form = DoctorProfileForm(request.POST, request.FILES, instance=doctor) if is_doctor(user) else None

        forms = [user_form]
        if patient_form:
            forms.append(patient_form)
        if doctor_form:
            forms.append(doctor_form)

        if all(form.is_valid() for form in forms):
            user_form.save()
            if patient_form:
                patient_profile = patient_form.save(commit=False)
                patient_profile.user = user
                patient_profile.save()
            if doctor_form:
                doctor_profile = doctor_form.save(commit=False)
                doctor_profile.user = user
                doctor_profile.save()
            return redirect('comptes:profile')

        context = self.get_context_data(**kwargs)
        context['form'] = user_form
        context['patient_form'] = patient_form
        context['doctor_form'] = doctor_form
        return self.render_to_response(context)
