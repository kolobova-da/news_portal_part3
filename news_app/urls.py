from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Главная и новости
    path('', views.home_view, name='home'),
    path('news/<int:pk>/', views.news_detail_view, name='news_detail'),
    path('news/add/', views.news_create_view, name='news_create'),
    path('news/<int:pk>/edit/', views.news_edit_view, name='news_edit'),
    path('news/<int:pk>/delete/', views.news_delete_view, name='news_delete'),
    
    # Аутентификация
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
]