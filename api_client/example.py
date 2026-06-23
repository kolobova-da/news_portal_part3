from client import NewsAPIClient

def main():
    print("=" * 60)
    print("Тестирование API новостного портала")
    print("=" * 60)
    
    client = NewsAPIClient("http://127.0.0.1:8000")
    
    print("\n1. Регистрация...")
    result = client.register("testuser", "test@example.com", "testpass123")
    print(f"Результат: {result}")
    
    print("\n2. Вход...")
    result = client.login("testuser", "testpass123")
    print(f"Результат: {result}")
    
    if 'token' in result:
        print("\n3. Создание новости...")
        result = client.create_news(
            "Тестовая новость",
            "Краткое описание",
            "Полный текст новости. " * 10
        )
        print(f"Результат: {result}")
        
        print("\n4. Получение новостей...")
        news = client.get_news()
        print(f"Новостей: {len(news.get('results', []))}")
    
    print("\n" + "=" * 60)
    print("Тестирование завершено!")

if __name__ == "__main__":
    main()