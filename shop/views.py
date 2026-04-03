from django.shortcuts import render, redirect
from .models import Product
from django.http import JsonResponse


def home(request):
    products = Product.objects.all()
    cart = request.session.get('cart', {})

    return render(request, 'index.html', {
        'products': products,
        'cart': cart
    })


def add_to_cart(request, id):
   
    print("ADD TO CART CALLED")  
    product = Product.objects.get(id=id)

    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart
    print(request.session['cart'])
    return redirect('home')


def cart(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(id__in=[int(id) for id in cart.keys()])

    cart_items = []
    total = 0

    for product in products:
        quantity = cart.get(str(product.id))
        total += product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })



def increase_quantity(request, id):
    cart = request.session.get('cart', {})
    id = str(id)

    if id in cart:
        cart[id] += 1

    request.session['cart'] = cart
    return redirect('cart')


def decrease_quantity(request, id):
    cart = request.session.get('cart', {})
    id = str(id)

    if id in cart:
        cart[id] -= 1
        if cart[id] <= 0:
            del cart[id]

    request.session['cart'] = cart
    return redirect('cart')


def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    id = str(id)

    if id in cart:
        del cart[id]

    request.session['cart'] = cart
    return redirect('cart')

def wishlist(request):
    wishlist = request.session.get('wishlist', {})

    products = Product.objects.filter(id__in=[int(id) for id in wishlist.keys()])

    wishlist_items = []

    for product in products:
        wishlist_items.append({
            'product': product
        })

    return render(request, 'wishlist.html', {
        'wishlist_items': wishlist_items
    })




def add_to_wishlist(request, id):
    wishlist = request.session.get('wishlist', {})
    wishlist[str(id)] = 1
    request.session['wishlist'] = wishlist

    return JsonResponse({'status': 'added'})


def remove_from_wishlist(request, id):
    wishlist = request.session.get('wishlist', {})
    id = str(id)

    if id in wishlist:
        del wishlist[id]

    request.session['wishlist'] = wishlist
    return JsonResponse({'status': 'removed'})   # ✅ back to wishlist page