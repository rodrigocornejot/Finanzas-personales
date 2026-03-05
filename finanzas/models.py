from django.db import models

class Categoria(models.Model):

    TIPO_CHOICES = [
        ('INGRESO', 'Ingreso'),
        ('EGRESO', 'Egreso'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)

    def __str__(self):
        return self.nombre


class Movimiento(models.Model):

    TIPO = (
        ('INGRESO','Ingreso'),
        ('EGRESO','Egreso')
    )

    tipo = models.CharField(max_length=10, choices=TIPO)
    concepto = models.CharField(max_length=200)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.concepto} - {self.monto}"