from django.contrib import admin
from django.urls import path

from core import views as core
from alumno import views as alumno
from registro import views as registro
from contacto import views as contacto
from error_reports import views as error_reports

urlpatterns = [
    #path('admin/', admin.site.urls), <- ESTA ESTÁ por defecto, la comentamos
    #Paths con 2 parametros: endpoint, controller, nombre 
    path('', core.index, name='index'),
    path('pilar/', core.pilar, name='pilar'),
    path('onePage/', core.onePage, name='onePage'),
    path('alumno/', alumno.contacto_view, name='alumno'),
    path('registro/', registro.registro_view, name='registro'),
    path('contacto/', contacto.registrar_mensaje, name='contacto'),
    path('reportes-error/', error_reports.reporte_error_view, name='reporte_error'),
    path('obtener-reportes/', error_reports.obtener_reportes_view, name='obtener_reportes'),
]