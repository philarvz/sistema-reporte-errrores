from django.shortcuts import render

# Create your views here.
def index(request):
    print("Alguien entro a la pagina principal")
    return render(request, 'core/index.html')
def onePage(request):
    return render(request, 'core/onePage.html')
def pilar(request):
    return render(request, 'core/pilar.html')