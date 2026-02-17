from django.shortcuts import render

from alumno.alumno import alumno
from django.shortcuts import render
from .forms import ContactoForm

def pintarAlumno(request):
    a1 = alumno("Pilar", "Higareda", 20, "20233tn070")

    ##me esta llegando info de un form ?
    if request.method == 'POST':
         ##tratar la informacion
        nombre = request.POST.get('nombre', '')
        nombre = nombre.upper()
        return render (request, 'alumno/informacion.html', 
            {
                'seEnvio': True,
                'nombre': nombre
            }
         )

    ##render
    return render(request, 'alumno/informacion.html', 
        {
        'alumno1': a1,
        'alumno2': alumno("Luis", "Apellido", 22, "20233tn071"),
        }
    )

def contacto_view(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            # Los datos ya pasaron las validaciones de front y back
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            mensaje = form.cleaned_data['mensaje']
            
            print(f"--- NUEVO MENSAJE ---")
            print(f"Nombre: {nombre}\nEmail: {email}\nMensaje: {mensaje}")
            
            return render(request, 'alumno/informacion.html', {'form': form, 'success': True})
    else:
        form = ContactoForm()
    
    return render(request, 'alumno/informacion.html', {'form': form})
