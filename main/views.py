from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login
from .models import News, Appeal, Category
from .forms import AppealForm
from django.shortcuts import get_object_or_404
from django.http import HttpResponse, Http404

import os
from django.shortcuts import render
from django.http import FileResponse, Http404
from django.conf import settings

def documents_view(request):
    normative_docs = []
    forms_docs = []

    # Полные пути к папкам (относительно MEDIA_ROOT)
    normative_path = os.path.join(settings.MEDIA_ROOT, 'documents', 'normative')
    forms_path = os.path.join(settings.MEDIA_ROOT, 'documents', 'forms')

    # Отладка: Выводим пути в консоль
    print(f"DEBUG: MEDIA_ROOT = {settings.MEDIA_ROOT}")
    print(f"DEBUG: Normative path = {normative_path}")
    print(f"DEBUG: Forms path = {forms_path}")

    # Проверяем, существуют ли папки
    if os.path.exists(normative_path):
        print(f"DEBUG: Normative folder exists. Files: {os.listdir(normative_path)}")
        for filename in os.listdir(normative_path):
            if filename.lower().endswith(('.pdf', '.doc', '.docx', '.txt')):  # Фильтр по расширениям
                full_file_path = os.path.join(normative_path, filename)
                file_size = os.path.getsize(full_file_path)
                size_str = f"{file_size / 1024:.1f} KB" if file_size > 1024 else f"{file_size} B"
                doc_path = f"normative/{filename}"  # Относительный путь для URL
                normative_docs.append({
                    'name': filename,
                    'path': doc_path,
                    'size': size_str
                })
    else:
        print(f"DEBUG: Normative folder does NOT exist!")

    if os.path.exists(forms_path):
        print(f"DEBUG: Forms folder exists. Files: {os.listdir(forms_path)}")
        for filename in os.listdir(forms_path):
            if filename.lower().endswith(('.pdf', '.doc', '.docx', '.txt')):
                full_file_path = os.path.join(forms_path, filename)
                file_size = os.path.getsize(full_file_path)
                size_str = f"{file_size / 1024:.1f} KB" if file_size > 1024 else f"{file_size} B"
                doc_path = f"forms/{filename}"
                forms_docs.append({
                    'name': filename,
                    'path': doc_path,
                    'size': size_str
                })
    else:
        print(f"DEBUG: Forms folder does NOT exist!")

    # Сортировка по имени (опционально)
    normative_docs.sort(key=lambda x: x['name'])
    forms_docs.sort(key=lambda x: x['name'])

    context = {
        'normative_docs': normative_docs,
        'forms_docs': forms_docs,
    }
    print(f"DEBUG: Found {len(normative_docs)} normative docs, {len(forms_docs)} forms docs")
    return render(request, 'documents.html', context)

def download_document(request, filename):
    full_path = os.path.join(settings.MEDIA_ROOT, 'documents', filename)
    print(f"DEBUG: Download requested for {full_path}")
    if os.path.exists(full_path):
        response = FileResponse(open(full_path, 'rb'), as_attachment=True, filename=filename)
        return response
    else:
        print(f"DEBUG: File NOT found: {full_path}")
        raise Http404("Файл не найден")





# Главная страница
def home(request):
    news = News.objects.all().order_by('-pub_date')[:6]
    return render(request, 'main/index.html', {'news': news})

# Список всех новостей
def news_list(request):
    all_news = News.objects.all().order_by('-pub_date')
    return render(request, 'main/news_list.html', {'news': all_news})

# Детальная страница новости
def news_detail(request, news_id):
    news_item = get_object_or_404(News, id=news_id)
    return render(request, 'main/news_detail.html', {'news': news_item})

# Создание обращения
@login_required
def create_appeal(request):
    if request.method == 'POST':
        form = AppealForm(request.POST)
        if form.is_valid():
            appeal = form.save(commit=False)
            appeal.user = request.user
            appeal.save()
            messages.success(request, 'Ваше обращение принято! Номер: #{}'.format(appeal.id))
            return redirect('my_appeals')
    else:
        form = AppealForm()
    return render(request, 'main/create_appeal.html', {'form': form})

# Мои обращения
@login_required
def my_appeals(request):
    appeals = Appeal.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'main/my_appeals.html', {'appeals': appeals})

# Услуги
def services(request):
    services_list = [
        {'title': 'Справка о составе семьи', 'desc': 'Получение справки о составе семьи'},
        {'title': 'Разрешение на строительство', 'desc': 'Оформление разрешения на строительство'},
        {'title': 'Социальная помощь', 'desc': 'Оформление социальных выплат'},
        {'title': 'Земельные вопросы', 'desc': 'Регистрация земельных участков'},
    ]
    return render(request, 'main/services.html', {'services': services_list})

# Документы
def documents(request):
    return render(request, 'main/documents.html')

# Структура администрации
def departments(request):
    departments_list = [
        {'name': 'Отдел ЖКХ и благоустройства', 'head': 'Иванов И.И.', 'phone': '222-11-11'},
        {'name': 'Отдел образования', 'head': 'Петрова А.С.', 'phone': '222-22-22'},
        {'name': 'Отдел культуры и спорта', 'head': 'Сидоров В.В.', 'phone': '222-33-33'},
        {'name': 'Отдел социальной защиты', 'head': 'Кузнецова О.П.', 'phone': '222-44-44'},
    ]
    return render(request, 'main/departments.html', {'departments': departments_list})

# Карта района
def map_page(request):
    return render(request, 'main/map.html')

# Контакты
def contact(request):
    return render(request, 'main/contact.html')

# Регистрация
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

# Профиль пользователя
@login_required
def profile(request):
    user = request.user
    user_appeals = Appeal.objects.filter(user=user).order_by('-created_at')
    return render(request, 'users/profile.html', {
        'user': user,
        'appeals': user_appeals
    })