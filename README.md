# Hangman

[English](#english) | [Русский](#русский)

---

## English

A classic Hangman desktop game built with Python and `customtkinter`.

### Features

- 3 difficulty levels based on word length:
  - **Easy** — 4–6 letters
  - **Medium** — 7–9 letters
  - **Hard** — 10–12 letters
- Fetches random words from [randomapi.dev](https://randomapi.dev/).
- Automatic offline fallback: if the API is unreachable, words are picked from the local `words.txt` dictionary (2,600+ words) matching the selected difficulty.
- Dark theme and color-coded on-screen keyboard for guessed and missed letters.

### Installation & Run

```bash
pip install -r requirements.txt
python3 hangman.py
```

### Project Structure

- `hangman.py` — game logic and GUI
- `words.txt` — local fallback dictionary for offline mode
- `requirements.txt` — project dependencies

---

## Русский

Классическая игра «Виселица» с графическим интерфейсом на Python (`customtkinter`).

### Возможности

- 3 уровня сложности по длине слова:
  - **Easy** — 4–6 букв
  - **Medium** — 7–9 букв
  - **Hard** — 10–12 букв
- Получение случайных слов через [randomapi.dev](https://randomapi.dev/).
- Автоматический офлайн-режим: если API недоступен, слова берутся из локального словаря `words.txt` (2600+ слов) с учётом выбранной сложности.
- Тёмная тема и подсветка угаданных/неверных букв на экранной клавиатуре.

### Установка и запуск

```bash
pip install -r requirements.txt
python3 hangman.py
```

### Структура проекта

- `hangman.py` — логика игры и GUI
- `words.txt` — локальный словарь для офлайн-режима
- `requirements.txt` — зависимости проекта
