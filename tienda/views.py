from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Producto
from .forms import ProductoForms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

def index(request):
    return render(request,"index.html",{})


#crud
#c (create)
def crear_producto(request):
    #si el usuario envio el formulario 
    if request.method == "POST":
        form = ProductoForms(request.POST, request.FILES) #request.POST (SON TODOS LOS DATOS DEL FORMULARIO)
        print(request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Libro guardado correctamente")
            return redirect("lista_productos")
    else:
        form = ProductoForms()

    return render(request, "crear_producto.html",{"form":form})
#crud
# r (lectura de datos)   

def lista_productos(request):
    print(request)
    productos = Producto.objects.all()
    

    return render(request, "productos.html",{"productos":productos})



#crud 
# u (update)
def actualizar_producto(request, id):
    producto = Producto.objects.get(id=id)

    if request.method == "POST":
        form = ProductoForms(request.POST,request.FILES, instance=producto)
        
        if form.is_valid():
            form.save()
            messages.success(request,"Libro actualizado correctamente")
            return redirect("lista_productos")
    else:
        form = ProductoForms(instance=producto)
        

    return render(request, "actualizar_productos.html",{"form":form})



def borrar_producto(request, id):
    producto = Producto.objects.get(id=id)
    producto.delete()
    messages.success(request,"Producto borrado exitosamente")
    return redirect("lista_productos")







    


