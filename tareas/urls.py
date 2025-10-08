from django.urls import path
from .views import (TareaLista, TareaCrear, TareaDetalle, TareaEditar, TareaEliminar)

app_name = "tareas"

urlpatterns = [
    path("", TareaLista.as_view(), name = "tarea_list"),
    path("<int:pk>/", TareaDetalle.as_view(), name = "tarea_detail"),
    path("nueva/", TareaCrear.as_view(), name = "tarea_create"),
    path("<int:pk>/editar/", TareaEditar.as_view(), name = "tarea_update"),
    path("<int:pk>/eliminar/", TareaEliminar.as_view(), name = "tarea_delete")
]

# Configurar las URLs de la aplicación.
# Implementar vistas genéricas basadas en clases 
# (ListView, DetailView, CreateView, UpdateView, DeleteView) 
# para el modelo Tarea.