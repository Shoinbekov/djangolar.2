from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
import pytz

# 1. Главная страница с кнопками
def welcome(request):
    return render(request, 'main/welcome.html')

# 2. Список пользователей
def users(request):
    users_list = [
        {'full_name': 'John Doe', 'age': 28},
        {'full_name': 'Alice Smith', 'age': 32},
        {'full_name': 'Bob Johnson', 'age': 25},
    ]
    return render(request, 'main/users.html', {'users': users_list})

# 3. Время в разных городах
def city_time(request):
    cities = {
        'Almaty': 'Asia/Almaty',
        'Calgary': 'America/Edmonton',
        'Moscow': 'Europe/Moscow',
        'UTC': 'UTC'
    }
    city = request.GET.get('city', 'Almaty')
    tz = pytz.timezone(cities[city])
    current_time = datetime.now(tz).strftime('%H:%M:%S')
    return render(request, 'main/city_time.html', {'city': city, 'time': current_time, 'cities': cities.keys()})

# 4. Счётчик
def counter(request):
    count = request.session.get('count', 0)
    if 'add' in request.GET:
        count += 1
    elif 'reset' in request.GET:
        count = 0
    request.session['count'] = count
    return render(request, 'main/counter.html', {'count': count})
