from django.shortcuts import render
from registro.registro import registro
from .forms import ContactoForm

def registro_view(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            # Los datos ya pasaron las validaciones de front y back
            nombre = form.cleaned_data['nombre']
            matricula = form.cleaned_data['matricula']
            correo = form.cleaned_data['correo']
            telefono = form.cleaned_data['telefono']
            rfc = form.cleaned_data['rfc']
            contrasena = form.cleaned_data['contrasena']
            
            print(f"--- NUEVO MENSAJE ---")
            print(f"Nombre: {nombre}\nMatricula: {matricula}\nEmail: {correo}\nTelefono: {telefono}\nRFC: {rfc}\nContraseña: {contrasena}")
            
            return render(request, 'registro/registro.html', {'form': form, 'success': True})
    else:
        form = ContactoForm()
    
    return render(request, 'registro/registro.html', {'form': form})