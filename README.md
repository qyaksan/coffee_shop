1. Создайте и активируйте виртуальное окружение:  bash python -m venv venv .\venv\Scripts\activate      # Windows # source venv/bin/activate   # Mac/Linux
2. Установите зависимости:  bash pip install -r requirements.txt
3. Выполните миграции:  bash python manage.py migrate
4. Создайте суперпользователя (для доступа к админке и JWT):  bash python manage.py createsuperuser
5. Запустите сервер:  bash python manage.py runserver
