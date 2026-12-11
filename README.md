# Публикации

Мини-сервис на Django 6.1 и SQLite. Веб-интерфейс позволяет просматривать список статей, создавать статьи и редактировать их. Все записи сохраняются в SQLite.

## Запуск в Windows

В PowerShell из папки с `manage.py` выполните команды. Проект проверен на Python 3.15. Если папка `venv` уже есть и зависимости установлены, начните с миграций.

```powershell
py -3.15 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py runserver
```

Откройте [список статей](http://127.0.0.1:8000/articles).

## Страницы

| Путь | Действие |
| --- | --- |
| `/articles` | Посмотреть список статей |
| `/articles/create` | Создать статью |
| `/articles/<id>/edit` | Изменить статью |

Заголовок и текст обязательны. Максимальная длина заголовка — 160 символов, текста — 20 000 символов.

## JSON API

| Метод | Путь | Действие |
| --- | --- | --- |
| GET | `/api/articles` | Получить список статей |
| POST | `/api/articles` | Создать статью |
| GET | `/api/articles/<id>` | Получить одну статью |
| PUT | `/api/articles/<id>` | Обновить статью |

POST и PUT принимают JSON-объект с полями `title` и `content`. Ответ со статьёй содержит `id`, `title`, `content`, `created_at` и `updated_at`. При создании API возвращает статус 201, при ошибке в полях — 422.

```powershell
$uri = 'http://127.0.0.1:8000/api/articles'
$body = @{title = 'First article'; content = 'Initial text'} | ConvertTo-Json
$article = Invoke-RestMethod -Uri $uri -Method Post -ContentType 'application/json' -Body $body

$body = @{title = 'Updated article'; content = 'Updated text'} | ConvertTo-Json
Invoke-RestMethod -Uri "$uri/$($article.id)" -Method Put -ContentType 'application/json' -Body $body
```
