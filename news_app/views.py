from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.http import HttpResponseForbidden
from django.core.paginator import Paginator
from django.contrib import messages
from .models import News
from .forms import NewsForm


def home_view(request):
    """Главная страница со списком новостей"""
    news_list = News.objects.all().order_by('-date_created')
    paginator = Paginator(news_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'home.html', {'page_obj': page_obj})


def news_detail_view(request, pk):
    """Детальная страница новости"""
    news = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'news': news})


@login_required
def news_create_view(request):
    """Добавление новости (только для авторизованных)"""
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            news = form.save(commit=False)
            news.author = request.user
            news.save()
            messages.success(request, 'Новость добавлена!')
            return redirect('news_detail', pk=news.pk)
    else:
        form = NewsForm()
    return render(request, 'news_form.html', {'form': form})


@login_required
def news_edit_view(request, pk):
    """Редактирование новости (только для автора)"""
    news = get_object_or_404(News, pk=pk)
    if news.author != request.user:
        return HttpResponseForbidden("Вы не можете редактировать эту новость")
    
    if request.method == 'POST':
        form = NewsForm(request.POST, instance=news)
        if form.is_valid():
            form.save()
            messages.success(request, 'Новость обновлена!')
            return redirect('news_detail', pk=news.pk)
    else:
        form = NewsForm(instance=news)
    return render(request, 'news_form.html', {'form': form})


@login_required
def news_delete_view(request, pk):
    """Удаление новости (только для автора)"""
    news = get_object_or_404(News, pk=pk)
    if news.author != request.user:
        return HttpResponseForbidden("Вы не можете удалить эту новость")
    
    if request.method == 'POST':
        news.delete()
        messages.success(request, 'Новость удалена!')
        return redirect('home')
    return render(request, 'news_confirm_delete.html', {'news': news})


def register_view(request):
    """Регистрация нового пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


def logout_view(request):
    """Выход из системы"""
    logout(request)
    return redirect('home')


@login_required
def profile_view(request):
    """Профиль пользователя"""
    user_news = News.objects.filter(author=request.user).count()
    return render(request, 'profile.html', {'user_news_count': user_news})