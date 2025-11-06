from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_panaderia, name='inicio_panaderia'),
    path('ingredientes/agregar/', views.agregar_ingrediente, name='agregar_ingrediente'),
    path('ingredientes/', views.ver_ingredientes, name='ver_ingredientes'),
    path('ingredientes/editar/<int:ingrediente_id>/', views.actualizar_ingrediente, name='actualizar_ingrediente'),
    path('ingredientes/editar/guardar/<int:ingrediente_id>/', views.realizar_actualizacion_ingrediente, name='realizar_actualizacion_ingrediente'),
    path('ingredientes/borrar/<int:ingrediente_id>/', views.borrar_ingrediente, name='borrar_ingrediente'),
]