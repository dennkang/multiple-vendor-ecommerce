from django.shortcuts import render
from store.models import Product
from django.core.paginator import Paginator

# Create your views here.
def index (request):
    products = Product.objects.filter(status=Product.ACTIVE)
    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'index.html', {
        'page_obj': page_obj
    })

def about (request):
    return render(request, 'about.html')