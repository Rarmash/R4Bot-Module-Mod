# R4Bot-Module-Mod

Внешний модуль модерации для [R4Bot](https://github.com/Rarmash/R4Bot).

## Что делает
- добавляет `/mod ban`
- добавляет `/mod banid`
- добавляет `/mod kick`
- добавляет `/mod timeout`
- использует server core config из `servers.json`
- использует runtime services из `bot.r4_services`

## Требования
- R4Bot `>= 2.0`
- runtime context с `bot.r4_services`
- сервис `config`
- настроенные `accent_color` и `mod_role_id` в `servers.json`

## Структура
- `module.json` — метаданные модуля
- `cog.py` — Discord cog
- `requirements.txt` — зависимости для IDE и локальной проверки

## Установка в R4Bot
```powershell
python manage_modules.py install github:Rarmash/R4Bot-Module-Mod@master --enable
```

## Разработка
Для нормальной подсветки импортов в IDE и локальной проверки модуля рекомендуется установить зависимости:

```powershell
python -m pip install -r requirements.txt
```
