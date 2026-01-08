# Volunteer Movement REST API (Django REST Framework)

Готовое RESTful API для волонтёрского движения: привлечение волонтёров, организация мероприятий, информирование.

## Возможности
- CRUD для сущностей: Организации, Волонтёры, Мероприятия, Участия (заявки), Объявления
- JWT-аутентификация (SimpleJWT) обязательна для всех API-эндпоинтов
- Пагинация для всех списков
- Swagger UI (OpenAPI) через **drf-spectacular**, с кнопкой **Authorize** для ввода JWT

## Быстрый старт

### 1) Установка
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
```

### 2) Миграции и запуск
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 3) Swagger
- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

### 4) JWT
Получить токены:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"YOUR_PASSWORD"}'
```

Обновить access:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh":"<REFRESH_TOKEN>"}'
```

Регистрация (создаёт User + Volunteer):
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
        "username":"vol1",
        "password":"StrongPassword123!",
        "email":"vol1@example.com",
        "first_name":"Иван",
        "last_name":"Иванов",
        "phone":"+79990000000",
        "bio":"Хочу помогать на мероприятиях"
      }'
```

## Основные эндпоинты (CRUD)
Все эндпоинты требуют JWT (Bearer) кроме `/api/auth/*` и `/api/docs/*`.

- `/api/organizations/`
- `/api/volunteers/`
- `/api/events/`
- `/api/participations/`
- `/api/announcements/`

## Важно
По умолчанию используется SQLite (db.sqlite3). Для PostgreSQL достаточно заменить настройки DATABASES.
