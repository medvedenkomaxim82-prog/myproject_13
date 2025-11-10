from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Product
from .forms import ProductForm

def home(request):
    products = Product.objects.all()
    paginator = Paginator(products, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'shop/home.html', {'page_obj': page_obj})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            response = redirect('home')
            response.set_cookie('last_action', 'Товар додано!')
            return response
    else:
        form = ProductForm()
    return render(request, 'shop/add_product.html', {'form': form})
