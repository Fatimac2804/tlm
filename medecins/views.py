from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.db.models import Q

from .models import Doctor


class DoctorListView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Doctor
    template_name = 'medecins/doctor_list.html'
    context_object_name = 'doctors'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related('user')
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(
                Q(user__first_name__icontains=q) |
                Q(user__last_name__icontains=q) |
                Q(specialite__icontains=q) |
                Q(user__email__icontains=q)
            )
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '')
        return context
