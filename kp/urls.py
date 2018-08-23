from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('website.urls', namespace='website')),
    # path('', include('sistema.urls', namespace='sistema')),
] #+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
