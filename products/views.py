from rest_framework import filters, viewsets

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    List, retrieve, create, update and delete products.

    Query parameters for the list endpoint:
      ?search=<text>          search name, brand, description, category
      ?category=<id>          only products in this category id
      ?category_slug=<slug>   only products in this category slug
      ?min_price=<n>          price >= n
      ?max_price=<n>          price <= n
      ?available=true|false   filter by availability
      ?ordering=price         sort (prefix with - for descending); also
                              name, rating, created_at
    """

    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "brand", "description", "category__name"]
    ordering_fields = ["price", "name", "rating", "created_at"]

    def get_queryset(self):
        qs = Product.objects.select_related("category").all()
        params = self.request.query_params

        category = params.get("category")
        if category and category.isdigit():
            qs = qs.filter(category_id=int(category))

        category_slug = params.get("category_slug")
        if category_slug:
            qs = qs.filter(category__slug=category_slug)

        for param, lookup in (("min_price", "price__gte"), ("max_price", "price__lte")):
            value = params.get(param)
            if value:
                try:
                    qs = qs.filter(**{lookup: float(value)})
                except ValueError:
                    pass  # ignore a non-numeric value instead of erroring

        available = params.get("available")
        if available is not None:
            qs = qs.filter(is_available=available.lower() in ("1", "true", "yes"))

        return qs
