# Початковий словник - 5 записів
weather_data = {
    "День 1": [14.0, 3.5],
    "День 2": [6.2, -1.0],
    "День 3": [0.0, 2.0],
    "День 4": [11.5, -3.2],
    "День 5": [8.0, 0.5]
}

# 1. Реалізація функції виведення усіх значень словника
def print_all(weather):
    """Виведення на екран усіх значень словника."""
    
    if not weather:
        print("Словник порожній.")
        return
    for day, data in weather.items():
        print(f"День: {day} - Опади: {data[0]} мм - Температура: {data[1]} °C")
       
# 2. Реалізація функції додавання нового запису до словника
def add_record(weather):
    """Додавання нового запису до словника, обробляє некоректне введення та дублікати"""
    
    print("\n==== ДОДАВАННЯ НОВОГО ЗАПИСУ ====")
    day = input("Введіть назву дня у форматі День (число): ").strip()
    if not day:
        print("Помилка: назва дня не може бути порожньою!")
        return
    
    if day in weather:
        print(f"Увага: ключ '{day}' вже існує. Значення будуть оновлені.")
        
    try:
        precipitation = float(input("Введіть кількість опадів (мм): "))
        if precipitation < 0:
            print("Помилка: опади не можуть бути від'ємними!")
            return
        temperature = float(input("Введіть температуру повітря (°C): "))
        
        # Додавання / оновлення за допомогою оператора присвоєння (взято з прикладу)
        weather[day] = [precipitation, temperature]
        print(f"Запис для '{day}' успішно доданий/оновлений!")
    except ValueError:
        print("Помилка введення: опади та температура мають бути числовими значеннями.")

# 3. Реалізація функції видалення запису зі словника
def delete_record(weather):
    """Видаляє запис та обробляє неіснуючий ключ"""
    
    print("\n==== ВИДАЛЕННЯ ЗАПИСУ ====")
    day = input("Введіть день, який потрібно видалити: ").strip()
    try:
        # Видалення елемента за допомогою операції del з обробкою KeyError (Лекція 6)
        del weather[day]
        print(f"Запис для '{day}' успішно видалено.")
    except KeyError:
        print(f"Помилка (KeyError): ключ '{day}' відсутній у словнику!")

# 4. Реалізація функції перегляду вміста словника за відсортованими ключами
def print_sorted(weather):
    """Виводить записи за відсортованими днями, за допомогою функції sorted()"""
    
    if not weather:
        print("Словник порожній.")
        return
    
    # Створення відсортованого словника за ключами (взято з прикладу)
    sorted_weather = {k: weather[k] for k in sorted(weather.keys())}
    for day, data in sorted_weather.items():
        print(f"День: {day} -> Опади: {data[0]} мм, Температура: {data[1]} °C")

# 5. Розв’язання завдання до варіанта
def calculate_by_type(weather):
    """Визначення кількості опадів у вигляді снігу та дощу"""
    
    print("\n==== ЗВІТ: ДОЩ / СНІГ (Варіант 7) ====")
    if not weather:
        print("Словник порожній.")
        return
        
    total_rain = 0.0
    total_snow = 0.0
    
    for day, data in weather.items():
        precipitation = data[0]
        temperature = data[1]
        
        # Дощ іде якщо температура вище 0°C якщо ні то сніг
        if temperature > 0:
            total_rain += precipitation
        else:
            total_snow += precipitation
            
    print(f"Загальна кількість опадів у вигляді ДОЩУ (температура > 0°C): {total_rain:.1f} мм")
    print(f"Загальна кількість опадів у вигляді СНІГУ (температура <= 0°C): {total_snow:.1f} мм")
        
# Діалог        
def main_menu():
    """Діалог з користувачем для роботи з словником."""
    
    while True:
        print("\n======== МЕНЮ ========")
        print("1. Вивести всі записи")
        print("2. Додати запис")
        print("3. Видалити запис")
        print("4. Показати за відсортованими днями")
        print("5. Звіт: дощ / сніг")
        print("6. Вихід")
        
        choice = input("Оберіть пункт меню: ").strip()
        
        if choice == '1':
            print_all(weather_data)
        elif choice == '2':
            add_record(weather_data)
        elif choice == '3':
            delete_record(weather_data)
        elif choice == '4':
            print_sorted(weather_data)
        elif choice == '5':
            calculate_by_type(weather_data)
        elif choice == '6':
            print("Вихід з програми")
            break
        else:
            print("Невірний вибір номера пункту")

if __name__ == "__main__":
    main_menu()