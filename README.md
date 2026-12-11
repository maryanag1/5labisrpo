# Лабораторная работа № 5 — CI/CD с GitHub Actions

В проект добавлен workflow GitHub Actions для автоматического запуска unit-тестов из лабораторной № 4 после каждого `push`. Проверки выполняются на двух GitHub-hosted runner’ах: `ubuntu-latest` и `windows-latest`.

## Состав проекта

- `.github/workflows/main.yml` 
- `test_figures.py`
- `circle.py`, `rectangle.py`, `square.py`, `triangle.py` 
- `ТЕХНИЧЕСКАЯ_ДОКУМЕНТАЦИЯ_ЛАБОРАТОРНАЯ_5.md` 

## Проверка локально

Из папки репозитория запустите:

```
python3 -m unittest discover -v
```

На Windows можно использовать:

```
py -m unittest discover -v
```

Успешный запуск завершается строками `Ran 60 tests` и `OK`.

## Просмотр запуска на GitHub

После отправки workflow и тестов в нужный GitHub-репозиторий откройте вкладку **Actions**. Workflow `Unit tests` создаёт два запуска: для Ubuntu и Windows. 
