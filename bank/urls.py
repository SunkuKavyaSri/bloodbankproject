from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-donor/', views.donor_register, name='add_donor'),  # optional: if admin adds donors
    path('request-blood/', views.request_blood, name='request_blood'),
    path('donor-register/', views.donor_register, name='donor_register'),
    path('donor-login/', views.donor_login, name='donor_login'),
    path('donor-logout/', views.donor_logout, name='donor_logout'),
    path('update-stock/<int:stock_id>/', views.update_stock, name='update_stock'),
]
