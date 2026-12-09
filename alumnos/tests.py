from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from .models import Alumno, Grupo


class AlumnosTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('prueba', password='Prueba.2026')
        self.grupo = Grupo.objects.create(nombre='502', semestre=5)

    def datos(self):
        return {
            'matricula': '99999',
            'nombre': 'Ana',
            'apellidos': 'Prueba Uno',
            'fecha_nacimiento': '2009-05-10',
            'grupo': self.grupo.pk,
        }

    def test_lista_pide_sesion(self):
        r = self.client.get(reverse('lista_alumnos'))
        self.assertEqual(r.status_code, 302)

    def test_lista_con_sesion(self):
        self.client.login(username='prueba', password='Prueba.2026')
        r = self.client.get(reverse('lista_alumnos'))
        self.assertEqual(r.status_code, 200)

    def test_alta_valida(self):
        self.client.login(username='prueba', password='Prueba.2026')
        r = self.client.post(reverse('nuevo_alumno'), self.datos())
        self.assertIn(r.status_code, (200, 302))
        self.assertEqual(Alumno.objects.count(), 1)

    def test_matricula_repetida(self):
        self.client.login(username='prueba', password='Prueba.2026')
        self.client.post(reverse('nuevo_alumno'), self.datos())
        self.client.post(reverse('nuevo_alumno'), self.datos())
        self.assertEqual(Alumno.objects.count(), 1)

    def test_editar_sin_sesion(self):
        alumno = Alumno.objects.create(
            matricula='88888',
            nombre='Luis',
            apellidos='Prueba Dos',
            fecha_nacimiento='2009-03-15',
            grupo=self.grupo,
        )
        r = self.client.get(reverse('editar_alumno', args=[alumno.pk]))
        self.assertEqual(r.status_code, 302)
        self.assertIn('/login', r.url)

    def test_post_sin_csrf(self):
        c = Client(enforce_csrf_checks=True)
        c.login(username='prueba', password='Prueba.2026')
        r = c.post(reverse('nuevo_alumno'), {})
        self.assertEqual(r.status_code, 403)

    def test_contrasena_cifrada(self):
        self.assertTrue(self.user.password.startswith('pbkdf2_sha256$'))