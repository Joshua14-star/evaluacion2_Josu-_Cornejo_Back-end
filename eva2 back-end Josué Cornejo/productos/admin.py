from django.contrib import admin
from .models import Producto, CarritoItem

# Configuración del admin para Producto
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'precio')
    search_fields = ('nombre', 'descripcion')  # 🔍 Barra de búsqueda
    list_filter = ('precio',)  # 🧭 Filtro por precio (puedes usar otro campo si prefieres)
    ordering = ('nombre',)  # 📊 Ordenar alfabéticamente por nombre

# Configuración del admin para CarritoItem
class CarritoItemAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'subtotal_display')
    search_fields = ('producto__nombre',)  # 🔍 Buscar por nombre de producto
    list_filter = ('cantidad',)

    def subtotal_display(self, obj):
        return obj.subtotal()
    subtotal_display.short_description = 'Subtotal'

# Registrar modelos en el admin
admin.site.register(Producto, ProductoAdmin)
admin.site.register(CarritoItem, CarritoItemAdmin)
