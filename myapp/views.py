from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.contrib import messages
from django.http import JsonResponse
from . forms import ProductForm,UserInfoForm
from django.http import JsonResponse

# Create your views here.
def home(request):
    categories = Category.objects.all()
    product = Product.objects.filter(trending = 1)
    context = {'category':categories,'product': product}
    return render(request,'store/index.html',context)

def myadvert(request):
    if request.user.is_authenticated:
        advert = Product.objects.filter(user = request.user)
        user_info = UserInfo.objects.filter(user = request.user).first()
        context  = {'myadvert':advert,'userinfo':user_info}
    else:
        messages.info(request,'Login to continue')
        return redirect('login')
    return render(request,'store/myadvert.html',context)

def add_product(request):
    form = ProductForm(request.POST, request.FILES)
    if request.method == 'POST':
        if form.is_valid():
            product = form.save(commit=False)
            product.user = request.user
            product.save()
            return redirect('add_product')
        else:
            form = ProductForm()
    return render(request,'store/uploads.html',{'form':form})

def userinfo(request):
    if not request.user.is_authenticated:
        return redirect('login')
    form = UserInfoForm(request.POST,request.FILES)
    if request.method == 'POST':
        if form.is_valid():
            userinfo = form.save(commit=False)
            userinfo.user = request.user
            userinfo.save()
            return redirect('userinfo')
        else:
            form = UserInfoForm()
    return render(request,'store/myinfo.html',{'form':form})

def collection(request):
    category = Category.objects.all()
    context={'category':category}
    return render(request, 'store/collection.html',context)

def collectionview(request,slug):
    if(Category.objects.filter(slug =slug)):
        products = Product.objects.filter(category__slug = slug)
        category= Category.objects.filter(slug=slug).first()
        context ={'products':products,'category':category}
        return render(request, 'store/products/products.html',context)
    
    else:
        messages.warning(request,'no such category')
        return redirect('collection')
    
def productview(request, cate_slug, prod_slug):
    if(Category.objects.filter(slug = cate_slug)):
        if(Product.objects.filter(slug= prod_slug)):
            products = Product.objects.filter(slug= prod_slug).first()
            prod_owner = UserInfo.objects.filter(user = products.user).first()
            related_product = Product.objects.filter(category__slug = cate_slug).exclude(slug = prod_slug)
            context ={'products':products,'user info':prod_owner,'related_product':related_product}
        else:
            messages.error(request,"no such product")
            return redirect('collection')
    else:
        messages.error(request,"No such category")
        return redirect('collection')
    return render(request,'store/products/view.html',context)

def productlist(request):
    products = Product.objects.filter(status = 0).values_list('name',flat=True)
    mylist = list(products)
    return JsonResponse(mylist,safe=False)

def searchproduct(request):
    if request.method == "POST":
        searchItem = request.POST.get('productsearch')
        if searchItem == "":
            return redirect(request.META.get('HTTP_REFERER'))
        else:
            product = Product.objects.filter(name__contains=searchItem).first()

            if product:
                return redirect('collection/'+product.category.slug+'/'+ product.slug)
            else:
                messages.info(request,"product not found")
                return redirect(request.META.get('HTTP_REFERER'))

    return redirect(request.META.get('HTTP_REFERER'))

def checkout(request): 
    if request.method == 'POST':
        product_id = request.POST['product_id']
        prod_qty = int(request.POST.get('product_qty'))

        product = get_object_or_404(Product,id = product_id)

        if product.quantity < prod_qty:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'status': 'error',
                    'message': f"Only {product.quantity} available" 
                })
            else:
                messages.error(request, f"Only {product.quantity} available")
                return redirect('home')

        total_price = prod_qty * product.price

        request.session['checkout_data'] = {
            'product_id':product.id,
            'quantity':prod_qty,
            'total_price':total_price
        }

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({
                'status': 'success',
                'redirect_url': '/checkout/'
            })
        else:
            return redirect('/checkout/')

    
    checkout_data = request.session.get('checkout_data')
    if not checkout_data:
        return redirect('home')
    product = get_object_or_404(Product,id = checkout_data['product_id'])
    context = {'product':product,'quantity':checkout_data['quantity'],'total_price':checkout_data['total_price']}
    
    return render(request,'store/products/checkout.html',context)

def placeorder(request):
    if request.method == 'POST':

        checkout_data = request.session.get('checkout_data')

        if not checkout_data:
            messages.error(request,'Session has expired')
            return redirect('home')
        
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        phoneno = request.POST.get('phoneno')
        address = request.POST.get('address')
        city = request.POST.get('city')
        county = request.POST.get('county')
        street = request.POST.get('street')
        
        try:
            product = get_object_or_404(Product,id = checkout_data['product_id'])

            order = Order.objects.create(
                fname = fname,
                lname = lname,
                email = email,
                phoneno = phoneno,
                address = address,
                city = city,
                county = county,
                street = street,
                total_price = checkout_data['total_price']
            )

            OrderItem.objects.create(
                order = order,
                product =product,
                price = product.price,
                quantity = checkout_data['quantity']
            )

            product.quantity -= checkout_data['quantity']
            product.save()

            del request.session['checkout_data']
            messages.success(request, 'Order placed succefully')

            return redirect('home')
        
        except Exception as e:
            messages.error(request, f'Error processing your order: {str(e)}')
            return redirect('checkout')
    