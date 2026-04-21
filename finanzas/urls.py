from django.urls import path
from . import views

urlpatterns = [

    path('', views.menu, name='menu'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('agregar/', views.agregar_movimiento, name='agregar_movimiento'),

    path('categorias/', views.lista_categorias, name='lista_categorias'),

    path('categorias/nueva/', views.crear_categoria, name='crear_categoria'),

    path('categorias/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),

    path('categorias/eliminar/<int:id>/', views.eliminar_categoria, name='eliminar_categoria'),

    path('movimientos/', views.lista_movimientos, name='lista_movimientos'),

    path("gastos-fijos/", views.lista_gastos_fijos, name="lista_gastos_fijos"),

    path("gastos-fijos/agregar/", views.agregar_gasto_fijo, name="agregar_gasto_fijo"),

    path(
    "gastos-fijos/editar/<int:id>/",
    views.editar_gasto_fijo,
    name="editar_gasto_fijo"
),
]