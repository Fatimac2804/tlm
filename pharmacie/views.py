from django.urls import reverse_lazy
from django.views.generic import ListView
from pharmacie.models import Pharmacie
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic





# Create your views here.
class pharmacieListView(ListView):
    login_url = 'login'
    model = Pharmacie
    template_name = 'pharmacies/pharmacie_list.html'
    context_object_name = 'pharmacies'
    paginate_by = 20



class pharmacieDeleteView(ListView):
    model = Pharmacie
    template_name = 'pharmacie_delete.html'
    context_object_name = 'pharmacies'



class RendezVousCreateView(LoginRequiredMixin, generic.CreateView):
    login_url = 'login'
    model = Pharmacie
    fields = ['nom', 'adresse', 'telephone']
    template_name = 'pharmacies/pharmacies_form.html'
    success_url = reverse_lazy('pharmacies:list')