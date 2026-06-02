from django.shortcuts import render

from .models import Producto


def productos_nike(request):
    productos = Producto.objects.filter(destacado=True).order_by("nombre")
    return render(request, "inventario/productos.html", {"productos": productos})
