import requests

class NewsAPIClient:
    def __init__(self, base_url, token=None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        if token:
            self.session.headers.update({'Authorization': f'Token {token}'})
    
    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        try:
            return response.json()
        except:
            return {'status_code': response.status_code, 'text': response.text}
    
    def register(self, username, email, password):
        return self._request('POST', '/api/users/register/', json={
            'username': username, 'email': email, 'password': password
        })
    
    def login(self, username, password):
        result = self._request('POST', '/api/users/login/', json={
            'username': username, 'password': password
        })
        if 'token' in result:
            self.session.headers.update({'Authorization': f"Token {result['token']}"})
        return result
    
    def get_news(self, news_id=None, **params):
        if news_id:
            return self._request('GET', f'/api/news/{news_id}/')
        return self._request('GET', '/api/news/', params=params)
    
    def create_news(self, title, summary, content):
        return self._request('POST', '/api/news/', json={
            'title': title, 'summary': summary, 'content': content
        })
    
    def update_news(self, news_id, **kwargs):
        return self._request('PATCH', f'/api/news/{news_id}/', json=kwargs)
    
    def delete_news(self, news_id):
        response = self.session.delete(f"{self.base_url}/api/news/{news_id}/")
        return response.status_code