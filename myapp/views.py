from django.shortcuts import render,redirect,get_object_or_404
from .models import Product
from django.db.models import Q

# Create your views here.
def index(request):
    query=request.GET.get('search','')

    if query:
        products=Product.objects.filter(
            Q(product__icontains=query)|
            Q(category__icontains=query)
        )
    else:
        products=Product.objects.all()
    return render(request,'index.html',{'products':products, 'search':query})

def add_Product(request):
    if request.method=='POST':
        image=request.FILES.get('image')
        product=request.POST.get('product')
        price=request.POST.get('price')
        category=request.POST.get('category')
        Product.objects.create(image=image,product=product,price=price,category=category)
        return redirect('index')
    return render(request,'add.html')

def edit_Product(request,id):
    obj=get_object_or_404(Product,id=id)
    if request.method=='POST':
        
        obj.product=request.POST['product']
        obj.price=request.POST['price']
        obj.category=request.POST['category']

        new_image=request.FILES.get('image')

        if new_image:
            obj.image=new_image

        obj.save()
        return redirect('index')
    return render(request,'edit.html',{'obj':obj})

def delete_Product(request,id):
    obj=get_object_or_404(Product,id=id)
    obj.delete()
    return redirect('index')
