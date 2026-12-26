from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('styles/', views.styles, name='styles'),
    path('about/', views.about, name='about'),
    path('manage/', views.manage_styles, name='manage'),
    path('api/styles/', views.ArchitectureStyleListCreateAPIView.as_view(), name='styles_api'),
    path('api/styles/<int:pk>/', views.ArchitectureStyleDetailAPIView.as_view(), name='style_detail_api'),
]
