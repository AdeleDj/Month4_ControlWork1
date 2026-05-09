from django.shortcuts import render, get_object_or_404
from . import models


def category_list_view(request):
    if request.method == "GET":
        categories = models.Category.objects.all()
        context = {
            'categories': categories,
        }
        
    return render(
        request,
        template_name='categories.html',
        context=context
    )


def product_list_view(request):
    if request.method == "GET":
        products = models.Product.objects.all()
        context = {
            'products': products,
        }
    return render(
        request,
        template_name='products.html',
        context=context
    )


def category_products_view(request, id):
    if request.method == "GET":
        category = get_object_or_404(models.Category, id=id)
        products = models.Product.objects.filter(category=category)
        context = {
            'category': category,
            'products': products
        }
    return render(
        request,
        template_name='category_products.html',
        context=context
    )
