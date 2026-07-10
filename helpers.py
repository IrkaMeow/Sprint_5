# вспомогательный файл для генерации логина и пароля к тестам 
import random
import string

# генерируем email в формате имя_фамилия_номер когорты_любые 3 цифры@домен
def generate_email(first_name='Irina', last_name='Bodrova', cohort='qa50'):
    digits = '' 
    while len(digits) < 3:
        digits += str(random.randint(0,9))
    email = f'{first_name}_{last_name}_{cohort}_{digits}@yandex.ru'
    return email

# генерируем случайный пароль, по умолчанию 6 символов
def generate_password(length=6):
    symbols = string.ascii_letters + string.digits # объединяем английские буквы и цифры
    password = ''
    while len(password) < length:
        password += random.choice(symbols)
    return password
    

