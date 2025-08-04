from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Product, Category, Order, OrderItem, Staff
from django.utils.timezone import now, localtime
from django.db.models import Sum, Count, Q
import json
from django.http import JsonResponse
from django.db.models.functions import TruncDate
from django.views.decorators.http import require_POST
from datetime import datetime
from django.contrib import messages

@login_required
def dashboard_view(request):
    minuman_list = Product.objects.filter(category__name='Bar').order_by('name')
    makanan_list = Product.objects.filter(category__name='Kitchen').order_by('name')
    all_products = Product.objects.all().order_by('category__name', 'name')
    staff_list = Staff.objects.all()
    context = {
        'minuman_list': minuman_list,
        'makanan_list': makanan_list,
        'all_products': all_products,
        'staff_list': staff_list,
    }
    return render(request, 'kasir_app/dashboard.html', context)

@login_required
@require_POST
def create_order_view(request):
    data = json.loads(request.body)
    try:
        selected_staff = Staff.objects.get(id=data['staffId'])
    except Staff.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Staff tidak valid'}, status=400)

    order = Order.objects.create(
        staff=selected_staff,
        order_type=data['orderType'],
        payment_method=data['paymentMethod'],
    )

    total_amount = 0
    for item_data in data['items']:
        product = Product.objects.get(id=item_data['id'])
        quantity = int(item_data['quantity'])
        subtotal = product.price * quantity
        total_amount += subtotal

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            subtotal=subtotal
        )

    order.total_amount = total_amount
    order.save()

    return JsonResponse({'success': True, 'order_id': order.id})

@login_required
def kelola_barang_view(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        name = request.POST.get('name')
        price = request.POST.get('price')
        category_id = request.POST.get('category')
        category = Category.objects.get(id=category_id)

        if product_id:
            product = Product.objects.get(id=product_id)
            product.name = name
            product.price = price
            product.category = category
            product.save()
            messages.success(request, f"Barang '{name}' berhasil diperbarui.")
        else:
            Product.objects.create(name=name, price=price, category=category)
            messages.success(request, f"Barang '{name}' berhasil ditambahkan.")
        return redirect('kelola_barang')

    minuman_list = Product.objects.filter(category__name='Bar').order_by('name')
    makanan_list = Product.objects.filter(category__name='Kitchen').order_by('name')
    categories = Category.objects.all()
    context = {
        'minuman_list': minuman_list,
        'makanan_list': makanan_list,
        'categories': categories,
    }
    return render(request, 'kasir_app/kelola_barang.html', context)

@login_required
def hapus_barang_view(request, pk):
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=pk)
        product.delete()
    return redirect('kelola_barang')

@login_required
def history_view(request):
    today_local = localtime(now()).date()
    date_str = request.GET.get('tanggal', today_local.strftime('%Y-%m-%d'))
    
    try:
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        selected_date = today_local

    pembelian_harian = Order.objects.filter(created_at__date=selected_date)
    total_pendapatan_harian = pembelian_harian.aggregate(total=Sum('total_amount'))['total'] or 0
    jumlah_transaksi_harian = pembelian_harian.count()
    items_today = OrderItem.objects.filter(order__in=pembelian_harian)
    rekapan_bar = items_today.filter(product__category__name='Bar').values('product__name').annotate(total_keluar=Sum('quantity'))
    rekapan_kitchen = items_today.filter(product__category__name='Kitchen').values('product__name').annotate(total_keluar=Sum('quantity'))
    payment_counts = pembelian_harian.aggregate(
        count_cash=Count('id', filter=Q(payment_method='Cash')),
        count_qris=Count('id', filter=Q(payment_method='Qris'))
    )

    context = {
        'pembelian_harian': pembelian_harian,
        'rekapan_bar': rekapan_bar,
        'rekapan_kitchen': rekapan_kitchen,
        'selected_date_str': selected_date.strftime('%Y-%m-%d'),
        'total_pendapatan_harian': total_pendapatan_harian,
        'jumlah_transaksi_harian': jumlah_transaksi_harian,
        'jumlah_pembayaran_cash': payment_counts.get('count_cash', 0),
        'jumlah_pembayaran_qris': payment_counts.get('count_qris', 0),
    }
    return render(request, 'kasir_app/history.html', context)

@login_required
def hapus_order_view(request, pk):
    if request.method == 'POST':
        order = get_object_or_404(Order, pk=pk)
        order.delete()
    return redirect('history')

@login_required
def monthly_sales_json(request):
    sales_data = Order.objects.annotate(
        date=TruncDate('created_at')
    ).values('date').annotate(
        total=Sum('total_amount')
    ).values('date', 'total')

    events = []
    for sale in sales_data:
        events.append({
            'title': f"Pendapatan: {sale['total']}",
            'start': sale['date'].strftime('%Y-%m-%d'),
            'allDay': True,
        })
    
    return JsonResponse(events, safe=False)

def logout_view(request):
    logout(request)
    return redirect('login')