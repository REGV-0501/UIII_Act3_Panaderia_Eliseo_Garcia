from django.db import models

class Ingrediente(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    unidad_medida = models.CharField(max_length=50)
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    proveedor = models.CharField(max_length=100, blank=True, null=True)
    fecha_compra = models.DateField()
    stock_disponible = models.DecimalField(max_digits=10, decimal_places=2)

def __str__(self):
    return self.nombre

class Meta:
    verbose_name = "Ingrediente"
    verbose_name_plural = "Ingredientes"
