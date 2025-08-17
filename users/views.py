from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
from django.contrib import messages

from store.models import Product, Order, OrderItem
from .models import UserProfile
from store.forms import ProductForm

# Create your views here.

def vendor_detail (request, pk):
    user = User.objects.get(pk=pk)
    products = user.products.filter(status=Product.ACTIVE)

    return render(request, 'users/vendor_detail.html', {
        'user': user ,
        'products': products
    })

@login_required()
def mystore (request):
    products = request.user.products.exclude(status=Product.DELETED)
    order_items = OrderItem.objects.filter(product__user=request.user)

    return render(request, 'users/my_store.html',{
        'products':products,
        'order_items': order_items
    })

@login_required()
def store_orders (request, pk):
    order = get_object_or_404(Order, pk=pk)

    return render(request, 'users/store_orders.html', {'order': order})

@login_required()
def add_product (request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            title = request.POST.get('title')

            product = form.save(commit=False)
            product.user = request.user
            product.slug = slugify(title)
            product.save()

            messages.success(request,'New Product Added Successfully!')

            return redirect('mystore')

    else:
        form = ProductForm()

    return render(request, 'users/product_form.html', {'title':'Add Product','form': form})

@login_required()
def edit_product(request, pk):
    product = Product.objects.filter(user=request.user).get(pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()

            messages.success(request, 'Product Edit Was Successful!')

            return redirect('mystore')

    else:
        form = ProductForm(instance=product)


    return render(request, 'users/product_form.html', {
        'title':'Edit Product',
        'form': form,
        'product': product
    })

@login_required()
def delete_product(request, pk):
    product = Product.objects.filter(user=request.user).get(pk=pk)
    product.status = Product.DELETED
    product.save()

    messages.success(request, 'Product Removed from your Store!')

    return redirect('mystore')

@login_required()
def myaccount (request):
    return render(request, 'users/my_account.html')

def signup (request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            userprofile = UserProfile.objects.create(user = user)

            return redirect('index')

    else:
        form = UserCreationForm()

    return render(request, 'users/signup.html', {'form': form})