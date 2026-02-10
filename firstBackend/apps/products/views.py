from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product



PRODUCTS = []

class ProductListCreateView(APIView):
    def get(self, request):
        products=Product.objects.all()
        data=[
            {
                "id":p.id,
                "name":p.name,
                "price":str(p.price),
            }
            for p in products
        ]
        return Response(data)


    def post(self, request):
        product=Product.objects.create(
            name=request.data.get("name"),
            price=request.data.get("price"),
        )
        return Response(
            {
                "id":product.id,
                "name":product.name,
                "price":str(product.price)
            },
            status=status.HTTP_201_CREATED,
        )
