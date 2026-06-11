from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from .models import RendezVous
from .forms import RendezVousForm


class RendezVousListView(LoginRequiredMixin, generic.ListView):
    login_url = 'login'
    model = RendezVous
    template_name = 'rendez_vous/rendezvous_list.html'
    context_object_name = 'rendezvous_list'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related('patient__user', 'medecin__user', 'consultation')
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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = RendezVousForm()
        return context


class RendezVousCreateView(LoginRequiredMixin, generic.CreateView):
    login_url = 'login'
    model = RendezVous
    fields = ['patient', 'medecin', 'date_rendez_vous', 'statut', 'motif']
    template_name = 'rendez_vous/rendezvous_form.html'
    success_url = reverse_lazy('rendez_vous:list')


class RendezVousUpdateView(LoginRequiredMixin, generic.UpdateView):
    login_url = 'login'
    model = RendezVous
    fields = ['patient', 'medecin', 'date_rendez_vous', 'statut', 'motif']
    template_name = 'rendez_vous/rendezvous_form.html'
    success_url = reverse_lazy('rendez_vous:list')


class RendezVousDeleteView(LoginRequiredMixin, generic.DeleteView):
    login_url = 'login'
    model = RendezVous
    template_name = 'rendez_vous/rendezvous_confirm_delete.html'
    success_url = reverse_lazy('rendez_vous:list')

class RendezVousDetailView(LoginRequiredMixin, generic.DetailView):
    login_url = 'login'
    model = RendezVous
    template_name = 'rendez_vous/rendezvous_detail.html'
    context_object_name = 'rendezvous'
