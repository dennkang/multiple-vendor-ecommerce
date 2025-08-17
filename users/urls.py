from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('login/', auth_views.LoginView.as_view(template_name = 'users/login.html'), name='login'),
    path('my-account/', views.myaccount, name='myaccount'),
    path('my-store/', views.mystore, name='mystore'),
    path('my-store/order-details/<int:pk>/', views.store_orders, name='storeorders'),
    path('my-store/add-product/', views.add_product, name='addproduct'),
    path('my-store/edit-product/<int:pk>/', views.edit_product, name='editproduct'),
    path('my-store/delete-product/<int:pk>/', views.delete_product, name='deleteproduct'),
    path('vendors/<int:pk>/', views.vendor_detail, name='vendor_detail')
]