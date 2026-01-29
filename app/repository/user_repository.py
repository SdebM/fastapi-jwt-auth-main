from typing import Optional 
from app.repository.models import UserInDB



class UserRepository:
    """
    Repository для работы с пользователями.
    
    В реальном приложении здесь была бы работа с базой данных (SQL запросы).
    Для демонстрации используется in-memory хранилище.
    
    Принципы:
    - Repository отвечает только за данные
    - Не содержит бизнес-логику
    - Изолирует остальные слои от деталей хранения
    """


    def __init__(self):
        self._users: dict[str, UserInDB] = {
         "admin": UserInDB(
            username="admin",
            email="admin@example.com",
            full_name="Maxim_Admin",
            hashed_password=get_password_hash("admin123"),
            disabled=False 
         ),
         "user": UserInDB(
            username="user",
            email="user@example.com",
            full_name="Regular User",
            hashed_password=get_password_hash("user123"),
            disabled=False
         )
      }
