from django import forms
from .models import Movimiento, Categoria, GastoFijo

class MovimientoForm(forms.ModelForm):

    class Meta:
        model = Movimiento
        fields = ['tipo','concepto','monto','fecha','categoria']
        widgets = {
            'fecha': forms.DateInput(attrs={'type':'date'})
        }

class CategoriaForm(forms.ModelForm):

    class Meta:
        model = Categoria
        fields = ['nombre', 'tipo']

class GastoFijoForm(forms.ModelForm):

    class Meta:
        model = GastoFijo
        fields = ["nombre", "monto"]