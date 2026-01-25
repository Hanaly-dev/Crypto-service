# Crypto Price Service

## Описание

Это сервис для сбора и хранения текущих цен криптовалют **BTC/USD** и **ETH/USD** с биржи [Deribit](https://www.deribit.com/).  

Сервис включает:

- **Клиент для Deribit** на `aiohttp`, который каждую минуту получает индексные цены и сохраняет их в PostgreSQL.
- **API на FastAPI** для получения данных с тремя основными методами:
  - Получение всех сохранённых данных по валюте
  - Получение последней цены валюты
  - Получение цены валюты с фильтром по дате
- **Celery worker** для периодического сбора данных
- Поддержку работы в Docker-контейнерах (приложение + база данных + Redis)

---

## Установка и запуск

1.  Клонировать проект:

```bash
git clone https://gitlab.com/Hanaly-dev/crypto-service.git
cd crypto_service

2. Создать .env файл в корне проекта:

DATABASE_URL=your_database_url
REDIS_URL=your_redid_url

3. Запуск через Docker Compose:

docker compose up

API будет доступно по адресу: http://localhost:8000

Swagger UI: http://localhost:8000/docs

4. Celery Worker и Beat автоматически поднимаются в контейнерах и собирают цены каждые 1 минуту.

API

Все методы GET и требуют query-параметр ticker (btc_usd или eth_usd).

/prices/	Возвращает все данные по указанной валюте
/prices/latest	Возвращает последнюю цену указанной валюты
/prices/by-date	Возвращает цены валюты с фильтром по from_ts и to_ts (UNIX timestamp)


crypto_service/
├── alembic/                  
├── alembic.ini
├── app/                      
│   ├── api/                 
│   ├── core/                 
│   ├── db/                   
│   ├── repositories/         
│   ├── services/            
│   ├── workers/             
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── __init__.py
│   └── main.py
├── README.md
├── requirements.txt
├── tests/                    
│   ├── conftest.py
│   ├── test_price_repository.py
│   └── test_price_service.py
└── venv/               

Design Decisions:

Чистая архитектура и разделение слоёв:

    -services/ — бизнес-логика (получение и сохранение цен)

    -repositories/ — работа с базой (SQLAlchemy)

    -api/ — маршруты FastAPI, минимальная логика

    -workers/ — задачи Celery для периодического сбора данных

Использование Celery:

    -Задачи запускаются каждую минуту

    -Beat и Worker разделены для лучшей масштабируемости

Асинхронный клиент Deribit:

    -Использован aiohttp для асинхронных запросов к API биржи

    -Позволяет не блокировать Celery задачи

PostgreSQL + SQLAlchemy:

    -ORM используется для чистоты кода и упрощения работы с базой

    -Модели структурированы через Base SQLAlchemy

Docker:

    -Контейнеризация приложения, базы и Redis для простоты развертывания

    -.env позволяет легко менять настройки окружения

Unit-тесты с pytest:

    -Основные методы репозитория (PriceRepository) и сервиса (PriceService) покрыты unit-тестами

    -Тесты запускаются с реальной базой PostgreSQL, очищая данные после каждого теста

    -Асинхронные методы мокаются для стабильного и быстрого тестирования

    -Для запуска тестов используется:

        pytest -v

.env и конфиг:

    -Переменные окружения позволяют запускать проект локально и в Docker без изменения кода

    -Значения по умолчанию позволяют быстро тестировать проект без .env






