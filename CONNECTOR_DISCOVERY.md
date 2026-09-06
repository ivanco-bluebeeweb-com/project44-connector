# project44 Connector — Connector Discovery

**Category:** C46. Warehouse & 3PL Logistics Management  
**Vendor:** project44  
**Official Website:** https://www.project44.com

## 1. Официальный API
- **Базовый URL API:** `https://api.project44.com/api/v4`
- **Поддерживаемая модель авторизации:** OAuth 2.0 Client Credentials Grant

## 2. Архитектура сущностей
- Ключевые ресурсы платформы project44:
  - отслеживаемые грузы (/shipments)
  - трекинг-статусы (/tracking)
  - маршрутные события (/events)
  - перевозчики (/carriers)

## 3. Требования к отказоустойчивости и безопасности
- Соблюдение вендорных лимитов запросов (Rate Limiting) с экспоненциальной задержкой.
- Строгая валидация Pydantic-схем на входе и выходе каждого запроса.
- Тестовая точка проверки подключения: `GET /api/v4/carriers`.
