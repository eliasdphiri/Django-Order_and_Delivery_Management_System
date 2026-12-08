from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Product, Order
from .forms import ProductForm, OrderForm


@login_required
def index(request):
    # Staff see the dashboard. Customers see the order form and their own orders.
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.customer = request.user
            instance.save()
            return redirect('index')
    else:
        form = OrderForm()
    orders = Order.objects.filter(customer=request.user).select_related('product')
    context = {
        'form': form,
        'orders': orders,
    }
    return render(request, 'index.html', context)

@login_required
def home(request):
    return render(request, 'home.html', {})

@login_required
def orders(request):
    # Staff see every order. Customers only see their own.
    order_list = Order.objects.select_related('product', 'customer').order_by('-date')
    if not request.user.is_staff:
        order_list = order_list.filter(customer=request.user)
    return render(request, 'orders.html', {'order_list': order_list})

@login_required
def deliveries(request):
    return render(request, 'deliveries.html', {})

@login_required
def transfers(request):
    return render(request, 'transfers.html', {})

@login_required
def returns(request):
    return render(request, 'returns.html', {})

@login_required
def disposals(request):
    return render(request, 'disposals.html', {})

@login_required
def customers(request):
    return render(request, 'customers.html', {})

@login_required
def products(request):
    # The product catalogue is maintained by staff only.
    if not request.user.is_staff:
        return redirect('index')
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'{product.name} has been added')
            return redirect('products')
    else:
        form = ProductForm()
    product_list = Product.objects.all()
    context = {
        'form': form,
        'product_list': product_list,
    }
    return render(request, 'products.html', context)

@login_required
def vehicles(request):
    return render(request, 'vehicles.html', {})

@login_required
def users(request):
    return render(request, 'users.html', {})

@login_required
def routes(request):
    return render(request, 'routes.html', {})

@login_required
def reports(request):
    return render(request, 'reports.html', {})

@login_required
def settings(request):
    return render(request, 'settings.html', {})

@login_required
def get_help(request):
    return render(request, 'get_help.html', {})

@login_required
def customers_index(request):
    # The customer order page is rendered by the index view.
    return redirect('index')
