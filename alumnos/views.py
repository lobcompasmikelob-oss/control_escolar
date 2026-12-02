from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import DeleteView

from .forms import AlumnoForm
from .models import Alumno, Grupo


class CustomLoginView(LoginView):
    template_name = 'alumnos/login.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('lista_alumnos')
        return super().dispatch(request, *args, **kwargs)


@login_required
def lista_alumnos(request):
    # Captura el valor del input de búsqueda desde la URL (?q=...)
    query = request.GET.get('q', '')
    alumnos = Alumno.objects.all()

    # Aplica el filtro con Q e icontains si hay texto de búsqueda
    if query:
        alumnos = alumnos.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )

    # Ordenarlos alfabéticamente por apellidos
    alumnos = alumnos.order_by('apellidos')

    return render(request, 'alumnos/lista.html', {'alumnos': alumnos, 'query': query})


@login_required
def detalle_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)

    # Calcula el promedio usando Avg y protege el caso sin calificaciones
    resultado = alumno.calificacion_set.aggregate(promedio_general=Avg('calificacion'))
    promedio = resultado['promedio_general']

    if promedio is None:
        promedio = "Sin calificaciones registradas"

    return render(request, 'alumnos/detalle.html', {
        'alumno': alumno,
        'promedio': promedio
    })


@login_required
def nuevo_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno registrado')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm()

    return render(request, 'alumnos/form.html', {'form': form})


@login_required
def editar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Datos actualizados')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm(instance=alumno)

    return render(request, 'alumnos/form.html', {'form': form})


class AlumnoDelete(LoginRequiredMixin, DeleteView):
    model = Alumno
    template_name = 'alumnos/confirmar_baja.html'
    success_url = reverse_lazy('lista_alumnos')


# --- NUEVA VISTA: Total de alumnos por grupo con annotate y Count ---
@login_required
def resumen_grupos(request):
    grupos = Grupo.objects.annotate(total_alumnos=Count('alumno'))
    return render(request, 'alumnos/resumen_grupos.html', {'grupos': grupos})