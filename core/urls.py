from django.urls import path
from .views import (
    UnidadeListCreate, UnidadeDetail,
    SalaListCreate, SalaDetail,
    StatusListCreate, StatusDetail,
    BemListCreate, BemDetail
)

urlpatterns = [
    path("unidades/", UnidadeListCreate.as_view()),
    path("unidades/<int:pk>/", UnidadeDetail.as_view()),

    path("salas/", SalaListCreate.as_view()),
    path("salas/<int:pk>/", SalaDetail.as_view()),

    path("status/", StatusListCreate.as_view()),
    path("status/<int:pk>/", StatusDetail.as_view()),

    path("bens/", BemListCreate.as_view()),
    path("bens/<int:pk>/", BemDetail.as_view()),
]
