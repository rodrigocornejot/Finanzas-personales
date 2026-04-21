from django.shortcuts import render, redirect, get_object_or_404
from .models import Movimiento, Categoria, GastoFijo
from .forms import MovimientoForm, CategoriaForm, GastoFijoForm
from django.db.models import Sum

def menu(request):
    return render(request, 'menu.html')

from django.db.models import Sum

from django.db.models import Sum
from .models import Movimiento


def dashboard(request):

    ingresos = Movimiento.objects.filter(tipo='INGRESO').aggregate(Sum('monto'))['monto__sum'] or 0
    egresos = Movimiento.objects.filter(tipo='EGRESO').aggregate(Sum('monto'))['monto__sum'] or 0

    balance = ingresos - egresos


    ingresos_categoria = (
        Movimiento.objects
        .filter(tipo='INGRESO')
        .values('categoria__nombre')
        .annotate(total=Sum('monto'))
    )

    egresos_categoria = (
        Movimiento.objects
        .filter(tipo='EGRESO')
        .values('categoria__nombre')
        .annotate(total=Sum('monto'))
    )


    ingresos_labels = [c['categoria__nombre'] for c in ingresos_categoria]
    ingresos_data = [float(c['total']) for c in ingresos_categoria]

    egresos_labels = [c['categoria__nombre'] for c in egresos_categoria]
    egresos_data = [float(c['total']) for c in egresos_categoria]


    return render(request,'dashboard.html',{
        'ingresos': ingresos,
        'egresos': egresos,
        'balance': balance,

        'ingresos_labels': ingresos_labels,
        'ingresos_data': ingresos_data,

        'egresos_labels': egresos_labels,
        'egresos_data': egresos_data
    })

import json

def agregar_movimiento(request):

    form = MovimientoForm(request.POST or None)

    categorias_ingreso = list(
        Categoria.objects.filter(tipo='INGRESO')
        .values('id','nombre')
    )

    categorias_egreso = list(
        Categoria.objects.filter(tipo='EGRESO')
        .values('id','nombre')
    )

    if form.is_valid():
        form.save()
        return redirect('dashboard')

    return render(request,'movimientos/agregar_movimiento.html',{
        'form': form,
        'categorias_ingreso': json.dumps(categorias_ingreso),
        'categorias_egreso': json.dumps(categorias_egreso)
    })

def lista_categorias(request):

    categorias_ingreso = Categoria.objects.filter(tipo='INGRESO')
    categorias_egreso = Categoria.objects.filter(tipo='EGRESO')

    return render(request,'categorias/lista_categorias.html',{
        'categorias_ingreso': categorias_ingreso,
        'categorias_egreso': categorias_egreso
    })

def crear_categoria(request):

    form = CategoriaForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('lista_categorias')

    return render(request, 'categorias/crear_categoria.html', {
        'form': form
    })

def editar_categoria(request, id):

    categoria = get_object_or_404(Categoria, id=id)

    if request.method == "POST":

        form = CategoriaForm(request.POST, instance=categoria)

        if form.is_valid():
            form.save()
            return redirect("lista_categorias")

    else:
        form = CategoriaForm(instance=categoria)

    return render(request, "categorias/crear_categoria.html", {
        "form": form
    })


def eliminar_categoria(request,id):

    categoria = get_object_or_404(Categoria,id=id)
    categoria.delete()

    return redirect('lista_categorias')

def lista_movimientos(request):

    ingresos = Movimiento.objects.filter(tipo='INGRESO').order_by('-fecha')
    egresos = Movimiento.objects.filter(tipo='EGRESO').order_by('-fecha')

    return render(request,'movimientos/lista_movimientos.html',{
        'ingresos': ingresos,
        'egresos': egresos
    })

def lista_gastos_fijos(request):

    gastos = GastoFijo.objects.all()

    total = GastoFijo.objects.aggregate(
        total=Sum("monto")
    )["total"] or 0

    return render(request,"gastos_fijos/lista_gastos_fijos.html",{
        "gastos":gastos,
        "total":total
    })

def agregar_gasto_fijo(request):

    if request.method == "POST":

        form = GastoFijoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("lista_gastos_fijos")

    else:

        form = GastoFijoForm()

    return render(request,"gastos_fijos/agregar_gasto_fijo.html",{
        "form":form
    })

def editar_gasto_fijo(request, id):

    gasto = get_object_or_404(GastoFijo, id=id)

    if request.method == "POST":

        form = GastoFijoForm(request.POST, instance=gasto)

        if form.is_valid():
            form.save()
            return redirect("lista_gastos_fijos")

    else:

        form = GastoFijoForm(instance=gasto)

    return render(request,"gastos_fijos/editar_gasto_fijo.html",{
        "form":form
    })