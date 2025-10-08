from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Tarea

TASK_FIELDS = ["titulo", "descripcion", "prioridad", "vigente", "fecha_limite"]

class TareaLista(ListView):
    model = Tarea
    template_name = "tareas/tarea_list.html"
    context_object_name = "tareas"

class TareaDetalle(DetailView):
    model = Tarea
    template_name = "tareas/tarea_detail.html"

class TareaCrear(CreateView):
    model = Tarea
    fields = TASK_FIELDS
    template_name = "tareas/tarea_form.html"
    success_url = reverse_lazy("tareas:tarea_list")

class TareaEditar(UpdateView):
    model = Tarea
    fields = TASK_FIELDS
    template_name = "tareas/tarea_form.html"
    success_url = reverse_lazy("tareas:tarea_list")

class TareaEliminar(DeleteView):
    model = Tarea
    template_name = "tareas/tarea_confirm_delete.html"
    success_url = reverse_lazy("tareas:tarea_list")