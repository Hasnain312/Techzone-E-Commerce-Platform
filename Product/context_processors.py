from .models import Category, ProductModel, Brand
from Check_Out.models import AddToCart


def header_context(request):
    category = Category.objects.all()
    product_apple = ProductModel.objects.filter(brand__brand_name="Apple")
    product_Samsung = ProductModel.objects.filter(brand__brand_name="Samsung")
    product_sony = ProductModel.objects.filter(brand__brand_name="Sony")
    product_microsoft = ProductModel.objects.filter(brand__brand_name="Microsoft")

    cart_items = []
    if request.user.is_authenticated:
        cart_items = AddToCart.objects.filter(user=request.user)

    return {
        'category': category,
        'product_apple': product_apple,
        'product_Samsung': product_Samsung,
        'product_sony': product_sony,
        'product_microsoft': product_microsoft,
        'cart_items': cart_items,
    }
