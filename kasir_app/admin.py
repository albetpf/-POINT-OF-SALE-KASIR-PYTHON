from django.contrib import admin
from .models import Category, Product, Order, OrderItem, Staff

# Kustomisasi tampilan untuk Order
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product'] # Agar lebih mudah memilih produk jika banyak
    extra = 0 # Tidak menampilkan form tambahan yang kosong

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'staff', 'order_type', 'payment_method', 'total_amount', 'created_at')
    list_filter = ('created_at', 'order_type', 'payment_method', 'staff')
    inlines = [OrderItemInline]

# Kustomisasi tampilan untuk Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock')
    list_filter = ('category',)
    search_fields = ('name',)

# Daftarkan model lainnya
admin.site.register(Category)
admin.site.register(Staff)