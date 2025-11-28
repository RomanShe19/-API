import requests


def get(url, params=None, timeout=10):
    """
    Выполняет GET запрос к указанному URL.
    
    Args:
        url (str): URL для запроса
        params (dict, optional): Параметры запроса (query parameters)
        timeout (int, optional): Таймаут запроса в секундах. По умолчанию 10.
    
    Returns:
        requests.Response: Объект ответа от сервера, если запрос успешен
        
    Raises:
        requests.exceptions.RequestException: При ошибке выполнения запроса
        requests.exceptions.HTTPError: При ошибке HTTP (статус код >= 400)
    """
    try:
        response = requests.get(url, params=params, timeout=timeout)
        
        # Базовая проверка статуса
        response.raise_for_status()
        
        return response
    
    except requests.exceptions.Timeout:
        raise requests.exceptions.Timeout(f"Запрос к {url} превысил время ожидания ({timeout} сек)")
    except requests.exceptions.HTTPError as e:
        # response.raise_for_status() уже вызвал HTTPError, перебрасываем его
        raise
    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(f"Ошибка при выполнении запроса: {e}")

