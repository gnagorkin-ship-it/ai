# ShadowTalk в Google Colab — инструкция «с нуля»

Ниже очень простые шаги. Делай по порядку, ничего не меняй.

## 0) Что нужно заранее
- Telegram-бот и его токен (`TELEGRAM_BOT_TOKEN`) от @BotFather.
- (Желательно) токен ngrok (`NGROK_AUTHTOKEN`) с сайта ngrok.

---

## 1) Открой Colab
1. Зайди на https://colab.research.google.com
2. Нажми **New Notebook**.

---

## 2) Вставь и запусти ячейку №1 (клонирование проекта)
Заменить нужно только `<YOUR_GIT_REPO_URL>`.

```python
!git clone <YOUR_GIT_REPO_URL> /content/shadowtalk
%cd /content/shadowtalk
```

Если видишь ошибку про доступ к репозиторию — значит ссылка или права неверные.

---

## 3) Вставь и запусти ячейку №2 (запуск one-click скрипта)
```python
!python colab_one_click_shadowtalk.py
```

---

## 4) Ответь на вопросы внизу вывода
Скрипт спросит:

1. `Enter TELEGRAM_BOT_TOKEN:`  
   Вставь токен бота (обязательно).

2. `Enter NGROK_AUTHTOKEN (or press Enter to skip):`  
   - если есть ngrok token — вставь;
   - если нет — просто Enter.

3. `Start Telegram bot polling now? [y/N]:`  
   - введи `y`, если хочешь сразу, чтобы бот отвечал в Telegram;
   - введи `n` или просто Enter, если нужен только API.

---

## 5) Что должно получиться
В конце увидишь блок `=== READY ===` и JSON с полем:
- `public_url` — это твоя публичная ссылка на API.

Проверь в браузере:
- `public_url + /docs` — Swagger страница API.

Пример: если `public_url = https://abc.ngrok-free.app`, открывай:
- `https://abc.ngrok-free.app/docs`

---

## 6) Проверка бота
Если выбрал `y` на запуск бота:
1. Открой Telegram.
2. Найди своего бота.
3. Отправь команду `/start`.

Если бот отвечает — всё работает.

---

## 7) Как остановить
Когда закончил тест:
- в Colab нажми **Stop** (квадрат) у выполняющейся ячейки
- или `Runtime -> Interrupt execution`.

Это нормально — процессы API/бота остановятся.

---

## Частые проблемы

### Проблема: «Bot token is invalid»
Причина: неверный `TELEGRAM_BOT_TOKEN`.  
Решение: возьми новый токен у @BotFather и запусти ячейку снова.

### Проблема: ngrok не дал ссылку
Причина: лимиты/проблема с ngrok.  
Решение: добавь `NGROK_AUTHTOKEN` и перезапусти скрипт.

### Проблема: после перезапуска Colab всё пропало
Это нормально. Colab временный.  
Просто снова выполни шаги 2–4.

---

## Самый короткий вариант
Если совсем кратко, тебе нужно только 2 команды:

```python
!git clone <YOUR_GIT_REPO_URL> /content/shadowtalk
%cd /content/shadowtalk
!python colab_one_click_shadowtalk.py
```

Потом просто отвечаешь на 2–3 вопроса скрипта.
