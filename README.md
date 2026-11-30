# Лабораторная работа 6. Введение в FastAPI

**Выполнила:** Пронина А.Д.  
**Email:** meineys@bk.ru

## Запуск проекта

```bash
uv venv
uv sync
uv run uvicorn main:app --reload
```

Документация API доступна по адресам:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Реализованные эндпоинты

| Метод | Путь | Описание |
| --- | --- | --- |
| `GET` | `/` | Корневой маршрут (`Hello, FastAPI!`) |
| `GET` | `/info` | Информация о настройках из `.env` (`Pydantic Settings`) |
| `GET` | `/items/{item_id}` | Получение товара по ID с query-параметром `q` и ошибкой `404` |
| `POST` | `/items/` | Создание товара с валидацией уникальности имени (`400`) |
| `PUT` | `/items/{item_id}` | Обновление товара с проверкой существования (`404`) и уникальности имени (`400`) |

## Отчет по этапам

### №1. Подготовительный этап
Создана директория `Pronina_AD`, инициализирован проект `uv` и базовое приложение FastAPI. Проверка корневого маршрута `GET /`:

![Корневой маршрут GET /](screenshots/01_get_root.png)

### №2. Эндпоинт с параметрами пути и query
Добавлен маршрут `GET /items/{item_id}?q=...`. Проверка запроса `GET /items/1?q=test`:

![GET /items/1?q=test](screenshots/02_get_item_200.png)

### №3. Модель Pydantic и POST-запрос
Описана модель `Item` и маршрут `POST /items/` для создания товара:

![POST /items/](screenshots/03_post_item.png)

### №4. Вынос маршрутов в роутер
Эндпоинты товаров перенесены в `app/routers/items.py` через `APIRouter`. Общий вид Swagger UI с подключённым роутером `items` и метаданными приложения:

![Swagger UI и роутер items](screenshots/04_router_docs.png)

### №5. Конфигурация через Pydantic Settings
Создан `app/config.py` и локальный `.env` (исключён из git через `.gitignore`). Маршрут `GET /info` возвращает настройки из `.env` (`items_per_page: 20`):

![Настройки GET /info](screenshots/05_get_info.png)

### №6. Обработка ошибок и расширение документации
Добавлены `fake_db`, `HTTPException(404)`, `Path`, `Query`, `Field` и метаданные `FastAPI`. При запросе несуществующего товара (`item_id=999`) возвращается `404 Not Found`:

![Ошибка 404 Not Found](screenshots/06_get_item_404.png)

### №7. Обновление товара и уникальность имени
Реализована проверка уникальности `name` при создании товара (повторный `POST /items/` с тем же именем возвращает `400 Bad Request`):

![Ошибка 400 при дубликате имени](screenshots/07_post_duplicate_400.png)

Реализован маршрут `PUT /items/{item_id}` для обновления существующего товара:

![Обновление товара PUT /items/1](screenshots/08_put_item_200.png)

### №8. Логирование
Подключён модуль `logging` для фиксации всех запросов, предупреждений и изменений товаров в консоли:

![Логи работы приложения](screenshots/09_logs.png)
