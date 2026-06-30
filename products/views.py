from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm


# Listar productos
def product_list(request):
    productos = Producto.objects.all()
    return render(request, 'products/product_list.html', {'productos': productos})


# Crear producto
def product_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado correctamente.')
            return redirect('product_list')
    else:
        form = ProductoForm()

    return render(request, 'products/product_form.html', {'form': form})


# Editar producto
def product_edit(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado correctamente.')
            return redirect('product_list')
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'products/product_form.html', {'form': form})


# Eliminar producto
def product_delete(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado correctamente.')
        return redirect('product_list')

    return render(request, 'products/product_confirm_delete.html', {'producto': producto})


def add_to_cart(request, product_id):
    product = get_object_or_404(Producto, id=product_id)

    cart = request.session.get('cart', {})

    product_id_str = str(product.id)

    if product_id_str in cart:
        cart[product_id_str]['qty'] += 1
    else:
        cart[product_id_str] = {
            'name': product.nombre,
            'price': float(product.precio),
            'qty': 1
        }

    request.session['cart'] = cart
    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})

    total = 0
    for item in cart.values():
        total += item['price'] * item['qty']

    return render(request, 'cart/cart_detail.html', {
        'cart': cart,
        'total': total
    })

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id_str = str(product_id)

    if product_id_str in cart:
        del cart[product_id_str]

    request.session['cart'] = cart
    return redirect('cart_detail')

def update_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id_str = str(product_id)

    if request.method == 'POST':
        cantidad = int(request.POST.get('cantidad', 1))

        if product_id_str in cart:
            if cantidad > 0:
                cart[product_id_str]['qty'] = cantidad
            else:
                del cart[product_id_str]

        request.session['cart'] = cart

    return redirect('cart_detail')

from .models import Pedido, ItemPedido
from django.contrib.auth.decorators import login_required

@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        messages.error(request, "El carrito está vacío.")
        return redirect('cart_detail')

    total = sum(item['price'] * item['qty'] for item in cart.values())

    pedido = Pedido.objects.create(
        usuario=request.user,
        total=total
    )

    for product_id, item in cart.items():
        producto = Producto.objects.get(id=product_id)

        ItemPedido.objects.create(
            pedido=pedido,
            producto=producto,
            cantidad=item['qty'],
            precio=item['price']
        )

    request.session['cart'] = {}

    messages.success(request, "¡Compra realizada con éxito!")
    return redirect('product_list')