# Блогикум

Финальная версия учебного проекта «Блогикум» на Django 5.1.

Реализованы регистрация и аутентификация, профили пользователей, публикации с изображениями, отложенные посты, пагинация, комментарии, удаление материалов с подтверждением, кастомные страницы ошибок, статичные страницы на CBV и файловый бэкенд электронной почты.

## Запуск

Требуется Python 3.12.

```bash
python -m venv venv
source venv/Scripts/activate
python -m pip install -r requirements.txt
python blogicum/manage.py migrate
python blogicum/manage.py runserver
```

Фикстуры можно загрузить командой:

```bash
python blogicum/manage.py loaddata db.json
```

## Проверка

```bash
python -m pytest
```

Отправленные письма сохраняются в директории `blogicum/sent_emails/`.
