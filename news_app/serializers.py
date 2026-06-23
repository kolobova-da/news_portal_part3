from rest_framework import serializers
from django.contrib.auth.models import User
from .models import News


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class NewsSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source='author.username')
    author_id = serializers.ReadOnlyField(source='author.id')
    
    class Meta:
        model = News
        fields = ['id', 'title', 'summary', 'content', 'author', 'author_name', 'author_id', 'date_created', 'date_updated']
        read_only_fields = ['author', 'date_created', 'date_updated']
    
    def validate_content(self, value):
        if len(value) < 50:
            raise serializers.ValidationError('Текст новости должен содержать минимум 50 символов')
        return value
    
    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError('Заголовок должен содержать минимум 5 символов')
        return value