from django import forms
from .models import ErrorReport


class ErrorReportForm(forms.ModelForm):
    class Meta:
        model = ErrorReport
        fields = ['titulo', 'descripcion', 'tipo_error', 'url', 'metodo_http', 'ip_cliente']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del error'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descripción detallada del error'}),
            'tipo_error': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 404, 500, 403'}),
            'url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'URL donde ocurrió el error'}),
            'metodo_http': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: GET, POST, PUT'}),
            'ip_cliente': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'IP del cliente (opcional)'}),
        }
        labels = {
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'tipo_error': 'Tipo de Error',
            'url': 'URL',
            'metodo_http': 'Método HTTP',
            'ip_cliente': 'IP del Cliente',
        }
