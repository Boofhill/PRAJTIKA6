from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),  # Это остаётся — правильно
    # path('documents/', include('chkalov_site.urls')),  # УДАЛИТЕ ЭТУ СТРОКУ! Она вызывает цикл

    #path('users/', include('users.urls')),
    #path('services/', include('services.urls')),
]

# Для работы с картинками в разработке
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
