import json
from http_client import get
from colorama import init, Fore, Style
from country_display import get_country_info

# Инициализация colorama для Windows
init(autoreset=True)


def get_random_dog():
    """Получает случайное изображение собаки и выводит ссылку."""
    url = "https://dog.ceo/api/breeds/image/random"
    
    try:
        print(f"\n{Fore.CYAN}Запрашиваю случайное изображение собаки...{Style.RESET_ALL}")
        response = get(url)
        
        data = response.json()
        
        if data.get("status") == "success" and "message" in data:
            image_url = data["message"]
            print(f"\n{Fore.GREEN}Ссылка на изображение:{Style.RESET_ALL}")
            print(f"{Fore.BLUE}{image_url}{Style.RESET_ALL}")
            return image_url
        else:
            print(f"{Fore.RED}Ошибка: Не удалось получить изображение{Style.RESET_ALL}")
            return None
    
    except Exception as e:
        print(f"{Fore.RED}Ошибка при выполнении запроса: {e}{Style.RESET_ALL}")
        return None


def get_url_from_input():
    """Запрашивает URL у пользователя."""
    url = input("\nВведите URL для запроса: ").strip()
    if not url:
        print(f"{Fore.RED}URL не может быть пустым!{Style.RESET_ALL}")
        return None
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    return url


def make_get_request():
    """Выполняет GET запрос по введенному URL."""
    url = get_url_from_input()
    if not url:
        return
    
    try:
        print(f"\n{Fore.CYAN}Выполняю GET запрос к: {url}{Style.RESET_ALL}")
        response = get(url)
        
        print(f"\n{Fore.GREEN}Статус код:{Style.RESET_ALL} {response.status_code}")
        print(f"\n{Fore.YELLOW}Тело ответа:{Style.RESET_ALL}")
        
        try:
            # Пытаемся вывести как JSON, если возможно
            json_data = response.json()
            print(json.dumps(json_data, indent=2, ensure_ascii=False))
        except:
            # Если не JSON, выводим как текст
            print(response.text)
    
    except Exception as e:
        print(f"{Fore.RED}Ошибка: {e}{Style.RESET_ALL}")


def show_country_info():
    """Запрашивает информацию о стране."""
    country = input("\nВведите название страны: ").strip()
    if not country:
        print(f"{Fore.RED}Название страны не может быть пустым!{Style.RESET_ALL}")
        return
    
    get_country_info(country)


def main():
    """Главная функция с меню."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'=' * 60}")
    print(" " * 15 + "Модуль для тестирования API")
    print("=" * 60 + Style.RESET_ALL)
    
    while True:
        print(f"\n{Fore.YELLOW}Выберите действие:{Style.RESET_ALL}")
        print("1 — GET по URL")
        print("2 — Страна")
        print("3 — Случайная собака")
        print("0 — Выход")
        
        choice = input(f"\n{Fore.CYAN}Ваш выбор:{Style.RESET_ALL} ").strip()
        
        if choice == '1':
            make_get_request()
        
        elif choice == '2':
            show_country_info()
        
        elif choice == '3':
            get_random_dog()
        
        elif choice == '0':
            print(f"\n{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
            break
        
        else:
            print(f"{Fore.RED}Неверный выбор! Пожалуйста, выберите 0, 1, 2 или 3.{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
