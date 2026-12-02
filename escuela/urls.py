from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from alumnos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Cambiamos auth_views.LoginView por tu vista personalizada
    path('login/', views.CustomLoginView.as_view(), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('alumnos/', views.lista_alumnos, name='lista_alumnos'),
    path('alumnos/<int:pk>/', views.detalle_alumno, name='detalle_alumno'),
    path('alumnos/nuevo/', views.nuevo_alumno, name='nuevo_alumno'),
    path('grupos/', views.resumen_grupos, name='resumen_grupos'),
    path('alumnos/<int:pk>/editar/', views.editar_alumno, name='editar_alumno'),
    path('alumnos/<int:pk>/baja/', views.AlumnoDelete.as_view(), name='baja_alumno'),
]