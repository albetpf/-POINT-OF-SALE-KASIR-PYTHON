from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('kelola-barang/', views.kelola_barang_view, name='kelola_barang'),
    path('kelola-barang/hapus/<int:pk>/', views.hapus_barang_view, name='hapus_barang'),
    path('history/', views.history_view, name='history'),
    path('history/hapus/<int:pk>/', views.hapus_order_view, name='hapus_order'),
    path('history/monthly-sales/', views.monthly_sales_json, name='monthly_sales_json'), # URL BARU
    path('create-order/', views.create_order_view, name='create_order'),
]