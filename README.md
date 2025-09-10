# qa_diplom_2

Дипломный проект, задание 2: реализация автотестов API учебного сервиса [Stellar Burgers](https://stellarburgers.nomoreparties.site/) с помощью библиотеки [pytest](https://docs.pytest.org/en/stable/) и с сохранением результатов тестирования в Allure-отчёт. Структура проекта:

- `allure_report/` - каталог с отчетом о тестировании
- `tests` - каталог с автотестами API
- `helpers` - каталог с моками для юнит-тестов
- `conftest.py` - файл с фикстурами

Список тестов был подробно описан в задании 2 дипломного проекта. Allure-отчёт находится в каталоге `allure_report`.

Все необходимые для запуска зависимости перечислены в `requirements.txt`. Перед запуском тестов рекомендуется создать виртуальное окружение:

```bash
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
```

Затем установить зависимости:

```bash
pip install -r requirements.txt
```

Теперь тесты готовы к запуску. Запуск всех тестов в одном конкретном файле:

```bash
pytest .\tests\test_create_user.py
```

Запуск тестов сразу во всех файлах с сохранением резльтатов в отчёт Allure:

```bash
pytest . --alluredir=allure_report
```

Просмотр отчёта в веб версии Allure:

```bash
allure serve allure_report
```
