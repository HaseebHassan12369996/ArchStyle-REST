from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import ArchitectureStyle
from .serializers import ArchitectureStyleSerializer


def home(request):
    return render(request, 'pages/home.html')


def styles(request):
    return render(request, 'pages/styles.html')


def about(request):
    return render(request, 'pages/about.html')


@ensure_csrf_cookie
def manage_styles(request):
    return render(request, 'pages/manage.html')


class ArchitectureStyleListCreateAPIView(generics.ListCreateAPIView):
    queryset = ArchitectureStyle.objects.all()
    serializer_class = ArchitectureStyleSerializer
    permission_classes = [AllowAny]


class ArchitectureStyleDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ArchitectureStyle.objects.all()
    serializer_class = ArchitectureStyleSerializer
    permission_classes = [AllowAny]
