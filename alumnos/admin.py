from django.contrib import admin
from .models import Alumno, Grupo, Materia, Inscripcion, Calificacion

@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'apellidos', 'nombre', 'grupo')
    search_fields = ('apellidos', 'matricula')
    list_filter = ('grupo',)

admin.site.register(Grupo)
admin.site.register(Materia)
admin.site.register(Inscripcion)
admin.site.register(Calificacion)
