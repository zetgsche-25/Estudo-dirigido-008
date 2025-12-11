from django.shortcuts import render
from django.http import HttpResponse

from rest_framework import generics

from .models import Unidade, Sala, Status, Bem, Categoria
from .serializers import (
    UnidadeSerializer,
    SalaSerializer,
    StatusSerializer,
    BemSerializer,
    CategoriaSerializer
)

# Home simples
def home(request):
    return HttpResponse("Bem-vindo ao sistema de inventário de bens!")


# =====================
# CRUD de UNIDADE
# =====================
class UnidadeListCreate(generics.ListCreateAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer


# =====================
# CRUD de SALA
# =====================
class SalaListCreate(generics.ListCreateAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer


# =====================
# CRUD de STATUS
# =====================
class StatusListCreate(generics.ListCreateAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


# =====================
# CRUD de BEM
# =====================
class BemListCreate(generics.ListCreateAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer


class BemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer


# =====================
# CRUD de CATEGORIA
# =====================
class CategoriaList(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class CategoriaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
