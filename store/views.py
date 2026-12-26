from django.shortcuts import render,get_object_or_404
from category.models import Category
from .models import Product
from store.models import Product
from carts.views import _cart_id
from django.http import HttpResponse
from carts.models import CartItem 

from django.core.paginator import EmptyPage,PageNotAnInteger,Paginator 
from django.db.models import Q

# Create your views here.
def store(request, category_slug=None):  #accepting slug defined in urls
    categories = None
    products= None
    if category_slug !=None:
        categories= get_object_or_404(Category,slug=category_slug) 
        products= Product.objects.filter(category=categories,is_available=True)  #brings all the products available of this categories inside the store slug
        paginator = Paginator(products, 2)
        page = request.GET.get('page')           
        paged_product= paginator.get_page(page)
        product_count=products.count() 
    else:
        products = Product.objects.all().filter(is_available=True).order_by('id')
        paginator = Paginator(products, 2) 
        page = request.GET.get('page')
        paged_product= paginator.get_page(page) #the fixed no. of products gets stored
        product_count = products.count()
    context={
       # 'products':products,  
        'products':paged_product,  # passing limited products
        'product_count':product_count,
    }
    return render(request,'store/store.html',context)

def product_detail(request, category_slug, product_slug):
    try:
        single_product = Product.objects.get(category__slug= category_slug, slug = product_slug) # get access to slug thorugh cateogory of this model
        in_cart = CartItem.objects.filter(cart__cart_id=_cart_id(request),product=single_product).exists() #cart is foreignkey of model Cart and we are accessing cart_id through cart,_cart_id(request) is a private  function that we created that stores session key
        #return HttpResponse(in_cart) 
    except Exception as e:   
        raise e
    
    context = {
        'single_product':single_product,
        'in_cart': in_cart,
    } 
    return render(request,'store/product_detail.html',context)


def search(request):
  #  return HttpResponse('just an inttro')
  if 'keyword' in request.GET:#checling if  request has the  keyword value or not, if it does that will be stored in keyword variable
      keyword= request.GET['keyword']
      if keyword: 
          products = Product.objects.order_by('-created_date').filter(Q(description__icontains=keyword) | Q(product_name__icontains=keyword)) #__icontains= looks to model fields, if found anything related to keyword then it'll return
          product_count = products.count()
  context={ 
      'products':products,
      'product_count':product_count,
  }
  return render(request,'store/store.html',context)