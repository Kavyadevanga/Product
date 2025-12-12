from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Product, ProductCategory, Order, OrderItem
import json

# Create your views here.
def product(request):
    if request.method == "POST":
        try:
            category_id = request.POST.get('category')
            
            # Check if category is selected
            if not category_id:
                print("No category selected")
                categories = ProductCategory.objects.all()
                products = Product.objects.all()
                context = {
                    'product': products,
                    'categories': categories,
                    'error': 'Please select a category'
                }
                return render(request, 'product.html', context)
            
            category = ProductCategory.objects.get(id=category_id)
            order = Order.objects.create(category=category)
            
            # Get the product quantities from the form
            products = Product.objects.all()
            order_created = False
            for prod in products:
                quantity_str = request.POST.get(f'product_{prod.id}')
                if quantity_str and int(quantity_str) > 0:
                    OrderItem.objects.create(
                        order=order,
                        product=prod,
                        quantity=int(quantity_str),
                        rate=prod.rate
                    )
                    order_created = True
            
            if not order_created:
                # Delete the order if no items were added
                order.delete()
                categories = ProductCategory.objects.all()
                products = Product.objects.all()
                context = {
                    'product': products,
                    'categories': categories,
                    'error': 'Please select at least one product with quantity'
                }
                return render(request, 'product.html', context)
            
            print(f"Order {order.id} created successfully with {order.items.count()} items")
            return redirect('order_success')  # Redirect to a success page
        except Exception as e:
            print(f"Error saving order: {e}")
            import traceback
            traceback.print_exc()
            categories = ProductCategory.objects.all()
            products = Product.objects.all()
            context = {
                'product': products,
                'categories': categories,
                'error': f'Error creating order: {str(e)}'
            }
            return render(request, 'product.html', context)
    
    if request.method == "GET":
        categories = ProductCategory.objects.all()
        products = Product.objects.all()
        context = {
            'product': products,
            'categories': categories
        }
        return render(request, 'product.html', context)

def order_success(request):
    return render(request, 'success.html')

def get_products_by_category(request):
    try:
        category_id = request.GET.get('category_id')
        if category_id:
            try:
                category = ProductCategory.objects.get(id=category_id)
                products = category.product_name.all()
            except ProductCategory.DoesNotExist:
                products = Product.objects.all()
        else:
            products = Product.objects.all()
        
        data = [
            {
                'id': pro.id,
                'name': pro.name,
                'rate': pro.rate
            }
            for pro in products
        ]
        return JsonResponse(data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)