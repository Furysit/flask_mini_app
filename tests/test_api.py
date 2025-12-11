import pytest
import json
from app import app

class TestClickAPI:
    
    def setup_method(self):
        self.app = app.test_client()
        self.app.testing = True
        
        self.app.post('/reset')
    
    def test_click_one(self):
        """Тест увеличения счетчика на 1"""
        
        response = self.app.post('/click_one')
        data = json.loads(response.data)
        assert response.status_code == 200
        assert data['clicks'] == 1
        
        response = self.app.post('/click_one')
        data = json.loads(response.data)
        assert data['clicks'] == 2
    
    def test_click_five(self):
        """Тест увеличения счетчика на 5"""
        response = self.app.post('/click_five')
        data = json.loads(response.data)
        assert response.status_code == 200
        assert data['clicks'] == 5
        
        response = self.app.post('/click_five')
        data = json.loads(response.data)
        assert data['clicks'] == 10
    
    def test_minus_three(self):
        """Тест уменьшения счетчика на 3"""
        self.app.post('/click_five')  # +5
        
        response = self.app.post('/minus_three')
        data = json.loads(response.data)
        assert response.status_code == 200
        assert data['clicks'] == 2  # 5 - 3 = 2
    
    def test_reset(self):
        """Тест сброса счетчика"""
        self.app.post('/click_one')  # +1
        self.app.post('/click_five')  # +5
        
        # Сбрасываем
        response = self.app.post('/reset')
        data = json.loads(response.data)
        assert response.status_code == 200
        assert data['clicks'] == 0
    
    def test_combined_operations(self):
        """Тест комбинированных операций"""
        self.app.post('/click_one')    # 1
        self.app.post('/click_five')   # 6
        self.app.post('/minus_three')  # 3
        self.app.post('/click_one')    # 4
        self.app.post('/reset')        # 0
        self.app.post('/click_five')   # 5
        
        response = self.app.post('/click_one')
        data = json.loads(response.data)
        assert data['clicks'] == 6
    
    def test_main_route(self):
        """Тест главной страницы"""
        response = self.app.get('/')
        assert response.status_code == 200
        assert 'text/html' in response.content_type

