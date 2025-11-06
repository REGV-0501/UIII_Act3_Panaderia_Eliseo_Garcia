from django.contrib import admin
from .models import Ingrediente # Solo Ingrediente por ahora

@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'unidad_medida', 'costo_unitario', 'proveedor', 'fecha_compra', 'stock_disponible')
    search_fields = ('nombre', 'proveedor')
    list_filter = ('unidad_medida', 'proveedor', 'fecha_compra')
    date_hierarchy = 'fecha_compra' # Para una navegación por fechas en el admin