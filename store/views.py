# from django.shortcuts import render

from contextlib import redirect_stderr
from django.http import HttpResponse, HttpResponseNotFound, Http404
# 

from django.urls import reverse
from rest_framework.viewsets import ModelViewSet
from store.models import Book
from store.serializers import BooksSerializer
from django.shortcuts import redirect


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BooksSerializer


# код для урока проект women
def index(request):
    return HttpResponse("Страница приложения women!")


def categories(request, cat_id):
    return HttpResponse(f"<h1> Поиск по категориям</h1><p>id:{cat_id}</p>")


def categories_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f"<h1> Поиск по категориям</h1><p>slug:{cat_slug}</p>")


def archive(request, year):
    if year > 2060:
        uri = reverse('cats', args=('music',)) # type: ignore
        return redirect(uri)
    if year > 2030:
        return redirect("home")
    if year > 2026:
        raise Http404()

    return HttpResponse(f"<h1>Арфив по годам</h1><p> year: {year}</p>")


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдена</h1>")
