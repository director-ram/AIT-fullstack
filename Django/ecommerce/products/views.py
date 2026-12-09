from django.http import Http404,HttpResponse,HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import render, get_object_or_404
from .models import Products



products = [
    {
        'id': 1,
        'name': 'product 1',
        'description': 'Description of Product 1',
        'price': 10.99,
    },
    {
        'id': 2,
        'name': 'product 2',
        'description': 'Description of Product 2',
        'price': 20.0,
    },
    {
        'id': 3,
        'name': 'product 3',
        'description': 'Description of Product 3',
        'price': 5.99,
    },
    {
        'id': 4,
        'name': 'product 4',
        'description': 'Description of Product 4',
        'price': 15.88,
    },
    {
        'id': 5,
        'name': 'product 5',
        'description': 'Description of Product 5',
        'price': 25.0,
    },
    {
        'id': 6,
        'name': 'product 6',
        'description': 'Description of Product 6',
        'price': 30.0,
    },
    {
        'id': 7,
        'name': 'product 7',
        'description': 'Description of Product 7',
        'price': 12.5,
    },
    {
        'id': 8,
        'name': 'product 8',
        'description': 'Description of Product 8',
        'price': 18.75,
    },
    {
        'id': 9,
        'name': 'product 9',
        'description': 'Description of Product 9',
        'price': 22.99,
    },
    {
        'id': 10,
        'name': 'product 10',
        'description': 'Description of Product 10',
        'price': 8.99,
    },
    {
        'id': 11,
        'name': 'product 11',
        'description': 'Description of Product 11',
        'price': 14.99,
    },
    {
        'id': 12,
        'name': 'product 12',
        'description': 'Description of Product 12',
        'price': 19.99,
    },
    {
        'id': 13,
        'name': 'product 13',
        'description': 'Description of Product 13',
        'price': 9.99,
    },
    {
        'id': 14,
        'name': 'product 14',
        'description': 'Description of Product 14',
        'price': 11.99,
    },
    {
        'id': 15,
        'name': 'product 15',
        'description': 'Description of Product 15',
        'price': 16.99,
    },
    {
        'id': 16,
        'name': 'product 16',
        'description': 'Description of Product 16',
        'price': 21.99,
    },
]
# Create your views here.
def product_list(request):
    return render(request, 'products/productList.html', context={'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Products, id=product_id)

    return render(request, 'products/productDetail.html', context={'product': product})

def products_db(request):
    products = Products.objects.all()

    context = {
        'products':products
    }

    return render(request,'products/productList.html',context)
