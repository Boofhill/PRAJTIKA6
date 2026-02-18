from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Главная страница
    path('', views.home, name='home'),

    # Новости
    path('news/', views.news_list, name='news_list'),
    path('news/<int:news_id>/', views.news_detail, name='news_detail'),

    # Обращения
    path('appeals/create/', views.create_appeal, name='create_appeal'),
    path('appeals/my/', views.my_appeals, name='my_appeals'),

    # Услуги
    path('services/', views.services, name='services'),

    # Быстрые ссылки
    path('documents/', views.documents, name='documents'),
    path('departments/', views.departments, name='departments'),
    path('map/', views.map_page, name='map'),
    path('contact/', views.contact, name='contact'),
    path('documents/', views.documents_view, name='documents'),
    path('download/<path:filename>/', views.download_document, name='download_document'),

    # Авторизация (используем встроенные представления Django)
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]

# Для работы с медиафайлами в разработке
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)