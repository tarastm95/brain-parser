from django.urls import path
from .views import HealthCheckView, ProductListCreateAPIView

urlpatterns = [
    path('health/', HealthCheckView.as_view(), name='health-check'),
    path('products/', ProductListCreateAPIView.as_view(), name='product-list')
]
