# upstream-hid-bundle

Переносимый пакет для запуска оригинального `turing-smart-screen-python` с
поддержкой SmartMonitor HID, без изменения исходного дерева оригинального
проекта.

## Структура пакета

- `overlay/`
  - HID-совместимые runtime-файлы из этого форка
- `overlay/upstream_hid_adapter/`
  - adapter, который строит временное объединённое runtime-дерево из:
    - оригинального upstream-проекта
    - HID overlay из этого пакета

## Порядок действий для конечного пользователя

### 1. Скачать оригинальный upstream-проект

Скачайте или клонируйте оригинальный проект, например:

```bash
git clone https://github.com/mathoudebine/turing-smart-screen-python.git turing-smart-screen-python-main
```

### 2. Скачать `upstream_hid_bundle`

Положите этот пакет рядом с оригинальным проектом.

Рекомендуемая структура:

```text
some-folder/
  turing-smart-screen-python-main/      <- оригинальный upstream-проект
  upstream_hid_bundle/                  <- этот пакет
```

### 3. Перейти в папку пакета

```bash
cd upstream_hid_bundle
```

### 4. Установить overlay-окружение

```bash
chmod +x install-bundle.sh
./install-bundle.sh
```

Этот шаг создаёт локальное виртуальное окружение внутри пакета и ставит
зависимости, нужные для HID SmartMonitor overlay.

### 5. Запустить configurator через adapter

```bash
./run-configure-with-upstream.sh ../turing-smart-screen-python-main
```

### 6. Выбрать SmartMonitor HID настройки и запустить

В configurator:

1. выбрать `SmartMonitor HID (experimental)`
2. выбрать `.dat` тему
3. нажать `Save and run`

### 7. Для следующих запусков можно сразу запускать монитор

```bash
./run-main-with-upstream.sh ../turing-smart-screen-python-main
```

## Быстрая сводка команд

```bash
cd upstream_hid_bundle
chmod +x install-bundle.sh run-configure-with-upstream.sh run-main-with-upstream.sh
./install-bundle.sh
./run-configure-with-upstream.sh ../turing-smart-screen-python-main
```

## Что происходит внутри

Adapter:

1. копирует оригинальный upstream-проект в `/tmp/tsp_upstream_hid_runtime`
2. накладывает поверх него HID-специфичные файлы из `overlay/`
3. запускает уже объединённое runtime-дерево

Это означает:

- оригинальный upstream-проект остаётся нетронутым
- HID-монитор работает через объединённый runtime
- classic-темы upstream остаются доступны, потому что merge начинается с
  оригинального проекта

## Что входит в overlay

Overlay содержит:

- `configure.py`
- `main.py`
- `smartmonitor-theme-editor.py`
- `install.sh`
- `run-configure.sh`
- `run-monitor.sh`
- `requirements.txt`
- `library/`
- `tools/`
- `res/smartmonitor/`
- `res/themes/*.dat`
- `upstream_hid_adapter/`

## Примечания

- Этот пакет не патчит оригинальный upstream-проект на месте
- Это внешний adapter / overlay-подход
- Виртуальное окружение пакета находится в `upstream_hid_bundle/venv`

## Поддержка проекта

Если проект оказался полезным, можно поддержать его развитие донатом:

TON Wallet:

`UQAnWldcIWfwKUmnJN5kMqW5VY6SuVwTtrnRpDEE_rilh8Qj`

Bitcoin (BTC):

`bc1qelwv8jm2j9pughk5rte0fap2gzvyhtgzwglutf`

Ethereum (ETH):

`0x6Ab5F41A4eF61E6F7517f4D89f759c94500e66e1`

Каждый донат помогает поддерживать проект и мотивирует развивать его дальше. Спасибо!
