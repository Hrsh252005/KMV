from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.public.urls')),
    path('portal/', include('apps.portal.urls')),
    path('broker/', include('apps.broker.urls')),
]
