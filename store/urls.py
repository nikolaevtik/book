from django.urls import path, register_converter #re_path, 
from . import views
from rest_framework.routers import SimpleRouter
from . import converters

router = SimpleRouter()

router.register(r'book', views.BookViewSet)

register_converter(converters.FourDigitYearConverter, "year4")

urlpatterns = [
    path('', views.index),  # теперь будет работать
    path('cats/<int:cat_id>/', views.categories),  # теперь будет работать
    path('cats/<slug:cat_slug>/', views.categories_by_slug),
    # re_path(r"^archive/(?P<year>[0-9]{4})/",views.archive),
    # re_path(r"^archive/(?P<year>[0-9]{4})",views.archive),
    path("archive/<year4:year>", views.archive)
]


urlpatterns += router.urls