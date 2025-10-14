from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, CarritoItem

# Lista de productos (pre-cargados)
def lista_productos(request):
    # Crear productos demo si no existen
    if Producto.objects.count() == 0:
        Producto.objects.create(nombre="Camiseta Azul", descripcion="Camiseta talla M", precio=12000)
        Producto.objects.create(nombre="Pantalón Negro", descripcion="Pantalón elegante", precio=25000)
        Producto.objects.create(nombre="Zapatos Deportivos", descripcion="Zapatos cómodos para correr", precio=45000)

    productos = Producto.objects.all()
    return render(request, 'productos/lista_productos.html', {'productos': productos})

# Agregar al carrito
def agregar_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    item, created = CarritoItem.objects.get_or_create(producto=producto)
    if not created:
        item.cantidad += 1
        item.save()
    return redirect('productos')

# Ver carrito
def ver_carrito(request):
    carrito_items = CarritoItem.objects.all()
    total = sum(item.subtotal() for item in carrito_items)
    return render(request, 'productos/carrito.html', {'carrito_items': carrito_items, 'total': total})

# Eliminar del carrito
def eliminar_carrito(request, item_id):
    item = get_object_or_404(CarritoItem, id=item_id)
    item.delete()
    return redirect('carrito')
