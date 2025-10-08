from django.contrib import admin
from .models import Tarea

@admin.register(Tarea)
class tareaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "descripcion", "prioridad", "vigente", "fecha_creacion", "fecha_limite")
    list_filter = ("vigente", "prioridad", "fecha_creacion")
    search_fields = ("titulo", "descripcion")

# ELEMENTOS : titulo, descripcion, prioridad, vigente, fecha_creacion, fecha_limite.
# Registrar el modelo Tarea en admin.py.
# 3. Configurar list_display, list_filter y search_fields 
# para mejorar la administración.

