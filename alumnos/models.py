from django.db import models

class Grupo(models.Model):
    nombre = models.CharField(max_length=10)
    semestre = models.IntegerField()

    def __str__(self):
        return self.nombre

class Alumno(models.Model):
    grupo = models.ForeignKey(Grupo, on_delete=models.PROTECT)
    matricula = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=80)
    fecha_nacimiento = models.DateField()

    def __str__(self):
        return f'{self.apellidos} {self.nombre}'
class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre

class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.alumno} - {self.materia}"

class Calificacion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    calificacion = models.DecimalField(max_digits=4, decimal_places=2)

    def __str__(self):
        return f"{self.alumno} | {self.materia}: {self.calificacion}"