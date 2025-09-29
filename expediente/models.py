from django.db import models

# Create your models here.
from django.db import models

class Documento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='imagenes/')
    archivo_pdf = models.FileField(upload_to='pdfs/')

    def __str__(self):
        return self.nombre
