from django.db import models

# Create your models here.
class autor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.nombre


class categoria(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class post(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(autor, null=True, blank=True, on_delete=models.SET_NULL)
    category = models.ForeignKey(categoria, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.titulo