from http_client import get
from colorama import init, Fore, Back, Style
import requests

# Инициализация colorama для Windows
init(autoreset=True)


def format_number(number):
    """Форматирует большое число с пробелами для удобства чтения."""
    return f"{number:,}".replace(",", " ")


def format_area(area):
    """Форматирует площадь с единицами измерения."""
    if area >= 1000000:
        return f"{area / 1000000:.2f} млн км²"
    elif area >= 1000:
        return f"{area / 1000:.2f} тыс. км²"
    else:
        return f"{area:.2f} км²"


def display_country_info(country_data):
    """
    Красиво отображает информацию о стране с цветами.
    
    Args:
        country_data (dict): Словарь с данными о стране от API
    """
    print("\n" + "=" * 80)
    
    # Название страны и флаг
    name = country_data.get("name", {})
    common_name = name.get("common", "Неизвестно")
    official_name = name.get("official", "")
    flag = country_data.get("flag", "")
    
    print(f"{Fore.CYAN}{Style.BRIGHT}{flag} {common_name}{Style.RESET_ALL}")
    if official_name and official_name != common_name:
        print(f"{Fore.WHITE}{Style.DIM}  {official_name}{Style.RESET_ALL}")
    
    print("=" * 80 + "\n")
    
    # Основная информация
    print(f"{Fore.YELLOW}{Style.BRIGHT}Основная информация:{Style.RESET_ALL}")
    
    # Столица
    capital = country_data.get("capital", [])
    if capital:
        print(f"  {Fore.GREEN}Столица:{Style.RESET_ALL} {', '.join(capital)}")
    
    # Регион и субрегион
    region = country_data.get("region", "")
    subregion = country_data.get("subregion", "")
    if region:
        print(f"  {Fore.GREEN}Регион:{Style.RESET_ALL} {region}", end="")
        if subregion:
            print(f" → {subregion}")
        else:
            print()
    
    # Континенты
    continents = country_data.get("continents", [])
    if continents:
        print(f"  {Fore.GREEN}Континент:{Style.RESET_ALL} {', '.join(continents)}")
    
    # Коды стран
    cca2 = country_data.get("cca2", "")
    cca3 = country_data.get("cca3", "")
    if cca2 or cca3:
        codes = []
        if cca2:
            codes.append(f"ISO 3166-1 alpha-2: {cca2}")
        if cca3:
            codes.append(f"ISO 3166-1 alpha-3: {cca3}")
        print(f"  {Fore.GREEN}Коды:{Style.RESET_ALL} {', '.join(codes)}")
    
    # Независимость
    independent = country_data.get("independent", None)
    if independent is not None:
        status = "Независимое государство" if independent else "Зависимая территория"
        print(f"  {Fore.GREEN}Статус:{Style.RESET_ALL} {status}")
    
    # Член ООН
    un_member = country_data.get("unMember", False)
    if un_member:
        print(f"  {Fore.GREEN}Член ООН:{Style.RESET_ALL} {Fore.CYAN}Да{Style.RESET_ALL}")
    
    print()
    
    # География
    print(f"{Fore.YELLOW}{Style.BRIGHT}География:{Style.RESET_ALL}")
    
    # Площадь
    area = country_data.get("area")
    if area:
        print(f"  {Fore.GREEN}Площадь:{Style.RESET_ALL} {format_area(area)} ({format_number(area)} км²)")
    
    # Координаты
    latlng = country_data.get("latlng", [])
    if len(latlng) == 2:
        print(f"  {Fore.GREEN}Координаты:{Style.RESET_ALL} {latlng[0]}°N, {latlng[1]}°E")
    
    # Границы
    borders = country_data.get("borders", [])
    if borders:
        print(f"  {Fore.GREEN}Граничит с:{Style.RESET_ALL} {', '.join(borders)}")
    
    # Выход к морю
    landlocked = country_data.get("landlocked", False)
    if landlocked:
        print(f"  {Fore.GREEN}Выход к морю:{Style.RESET_ALL} {Fore.RED}Нет (не имеет выхода к морю){Style.RESET_ALL}")
    else:
        print(f"  {Fore.GREEN}Выход к морю:{Style.RESET_ALL} {Fore.CYAN}Есть{Style.RESET_ALL}")
    
    print()
    
    # Демография
    print(f"{Fore.YELLOW}{Style.BRIGHT}Демография:{Style.RESET_ALL}")
    
    # Население
    population = country_data.get("population")
    if population:
        pop_str = format_number(population)
        if population >= 1000000:
            pop_str += f" ({population / 1000000:.2f} млн чел.)"
        elif population >= 1000:
            pop_str += f" ({population / 1000:.2f} тыс. чел.)"
        print(f"  {Fore.GREEN}Население:{Style.RESET_ALL} {pop_str}")
    
    # Коэффициент Джини
    gini = country_data.get("gini", {})
    if gini:
        year = list(gini.keys())[0] if gini else None
        value = list(gini.values())[0] if gini else None
        if year and value:
            print(f"  {Fore.GREEN}Коэффициент Джини ({year}):{Style.RESET_ALL} {value}")
    
    print()
    
    # Экономика
    print(f"{Fore.YELLOW}{Style.BRIGHT}Экономика:{Style.RESET_ALL}")
    
    # Валюты
    currencies = country_data.get("currencies", {})
    if currencies:
        currency_list = []
        for code, currency_info in currencies.items():
            name = currency_info.get("name", "")
            symbol = currency_info.get("symbol", "")
            if symbol and name:
                currency_list.append(f"{code} ({symbol}) - {name}")
            elif name:
                currency_list.append(f"{code} - {name}")
            else:
                currency_list.append(code)
        print(f"  {Fore.GREEN}Валюты:{Style.RESET_ALL} {', '.join(currency_list)}")
    
    print()
    
    # Культура
    print(f"{Fore.YELLOW}{Style.BRIGHT}Культура:{Style.RESET_ALL}")
    
    # Языки
    languages = country_data.get("languages", {})
    if languages:
        lang_list = [f"{lang_name}" for lang_name in languages.values()]
        print(f"  {Fore.GREEN}Языки:{Style.RESET_ALL} {', '.join(lang_list)}")
    
    # Демонимы
    demonyms = country_data.get("demonyms", {})
    if demonyms:
        eng_demonyms = demonyms.get("eng", {})
        if eng_demonyms:
            demonym_list = []
            if "m" in eng_demonyms:
                demonym_list.append(f"муж.: {eng_demonyms['m']}")
            if "f" in eng_demonyms:
                demonym_list.append(f"жен.: {eng_demonyms['f']}")
            if demonym_list:
                print(f"  {Fore.GREEN}Жители:{Style.RESET_ALL} {', '.join(demonym_list)}")
    
    print()
    
    # Техническая информация
    print(f"{Fore.YELLOW}{Style.BRIGHT}Техническая информация:{Style.RESET_ALL}")
    
    # Временные зоны
    timezones = country_data.get("timezones", [])
    if timezones:
        print(f"  {Fore.GREEN}Часовые пояса:{Style.RESET_ALL} {', '.join(timezones[:5])}", end="")
        if len(timezones) > 5:
            print(f" ... (всего {len(timezones)})")
        else:
            print()
    
    # Телефонный код
    idd = country_data.get("idd", {})
    if idd:
        root = idd.get("root", "")
        if root:
            print(f"  {Fore.GREEN}Телефонный код:{Style.RESET_ALL} {root}")
    
    # Домен верхнего уровня
    tld = country_data.get("tld", [])
    if tld:
        print(f"  {Fore.GREEN}Домены:{Style.RESET_ALL} {', '.join(tld)}")
    
    # Почтовый код
    postal_code = country_data.get("postalCode", {})
    if postal_code:
        format_str = postal_code.get("format", "")
        if format_str:
            print(f"  {Fore.GREEN}Формат почтового индекса:{Style.RESET_ALL} {format_str}")
    
    # Движение
    car = country_data.get("car", {})
    if car:
        side = car.get("side", "")
        signs = car.get("signs", [])
        car_info = []
        if side:
            side_ru = "справа" if side == "right" else "слева"
            car_info.append(f"Движение: {side_ru}")
        if signs:
            car_info.append(f"Знаки: {', '.join(signs)}")
        if car_info:
            print(f"  {Fore.GREEN}Автомобильное движение:{Style.RESET_ALL} {' | '.join(car_info)}")
    
    # Начало недели
    start_of_week = country_data.get("startOfWeek", "")
    if start_of_week:
        week_days = {
            "monday": "Понедельник",
            "sunday": "Воскресенье",
            "saturday": "Суббота"
        }
        week_day_ru = week_days.get(start_of_week, start_of_week)
        print(f"  {Fore.GREEN}Начало недели:{Style.RESET_ALL} {week_day_ru}")
    
    print()
    
    # Ссылки
    print(f"{Fore.YELLOW}{Style.BRIGHT}Ссылки:{Style.RESET_ALL}")
    
    maps = country_data.get("maps", {})
    if maps:
        google_maps = maps.get("googleMaps", "")
        openstreetmap = maps.get("openStreetMaps", "")
        if google_maps:
            print(f"  {Fore.GREEN}Google Maps:{Style.RESET_ALL} {Fore.BLUE}{google_maps}{Style.RESET_ALL}")
        if openstreetmap:
            print(f"  {Fore.GREEN}OpenStreetMap:{Style.RESET_ALL} {Fore.BLUE}{openstreetmap}{Style.RESET_ALL}")
    
    # Флаги
    flags = country_data.get("flags", {})
    if flags:
        png_flag = flags.get("png", "")
        if png_flag:
            print(f"  {Fore.GREEN}Флаг (PNG):{Style.RESET_ALL} {Fore.BLUE}{png_flag}{Style.RESET_ALL}")
    
    print("\n" + "=" * 80 + "\n")


def get_country_info(country_name):
    """
    Получает информацию о стране через API и отображает её.
    
    Args:
        country_name (str): Название страны для поиска
    """
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    
    try:
        print(f"\n{Fore.CYAN}Запрашиваю информацию о стране: {country_name}...{Style.RESET_ALL}")
        response = get(url)
        
        data = response.json()
        
        # API возвращает массив, берем первый элемент
        if isinstance(data, list) and len(data) > 0:
            country_data = data[0]
            display_country_info(country_data)
        else:
            print(f"{Fore.RED}Ошибка: Не удалось найти информацию о стране{Style.RESET_ALL}")
    
    except requests.exceptions.HTTPError as e:
        if "404" in str(e):
            print(f"{Fore.RED}Ошибка: Страна '{country_name}' не найдена{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Попробуйте ввести другое название страны{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}Ошибка: {e}{Style.RESET_ALL}")
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Ошибка при выполнении запроса: {e}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Неожиданная ошибка: {e}{Style.RESET_ALL}")


def main():
    """Главная функция для ввода названия страны и отображения информации."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'=' * 80}")
    print(" " * 20 + "Информация о странах мира")
    print("=" * 80 + Style.RESET_ALL)
    
    while True:
        print(f"\n{Fore.YELLOW}Введите название страны (или 'выход' для завершения):{Style.RESET_ALL}", end=" ")
        country_name = input().strip()
        
        if not country_name:
            print(f"{Fore.RED}Название страны не может быть пустым!{Style.RESET_ALL}")
            continue
        
        if country_name.lower() in ['выход', 'exit', 'quit', 'q']:
            print(f"\n{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
            break
        
        get_country_info(country_name)
        
        print(f"{Fore.CYAN}{'-' * 80}{Style.RESET_ALL}")


if __name__ == "__main__":
    main()

