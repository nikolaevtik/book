from django.contrib import admin
from django.urls import path, include
from store.views import page_not_found


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('',include('store.urls'))
]

handler404 = page_not_found