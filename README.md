# 🎙️ Voice Assistant

Голосовий асистент для Linux, який виконує команди голосом або текстом.
Мова розпізнається **локально** через faster-whisper, тому запис нікуди не надсилається.

## Можливості

- Голосові та текстові команди українською
- Нечіткий пошук: прощає дрібні помилки розпізнавання
- Віконце в кольорах поточної теми Caelestia
- Термінальний режим без графіки
- Власні команди через `commands.toml`

## Вимоги

- Linux (перевірено на Arch Linux + Hyprland)
- Python 3.11 або новіший
- Caelestia (вікно бере з неї кольори)
- Мікрофон

Системні пакети:

```bash
sudo pacman -S tk portaudio grim slurp swappy
```

Програми для команд за замовчуванням: `foot` та `brave`.

## Встановлення

```bash
git clone https://github.com/mayhemGG1/voice_assistant.git
cd voice_assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Для fish: `source venv/bin/activate.fish`.

Під час першого запуску завантажиться модель Whisper `small`, для цього потрібен інтернет.

## Запуск

```bash
python gui.py    # віконний режим
python main.py   # термінальний режим
```

У вікні напиши команду та натисни `Enter` або натисни кнопку «Сказати» (запис триває 5 секунд). `Esc` закриває вікно.

У терміналі порожній `Enter` вмикає мікрофон, а `вихід` завершує програму.

## Команди

| Команда | Дія |
|---|---|
| відкрий термінал | запускає `foot` |
| відкрий браузер | запускає `brave` |
| зроби скріншот | знімок області з редагуванням у swappy |

## Свої команди

Додай рядок у `commands.toml`:

```toml
[commands]
"відкрий файли" = ["thunar"]
```

Щоб нова фраза краще розпізнавалася, допиши її в `initial_prompt` у `listen.py`.

## Бінд у Hyprland (Lua-конфіг)

Заміни `/шлях/до` на свій шлях:

```lua
hl.bind("SUPER + A", hl.dsp.exec_cmd("/шлях/до/voice_assistant/venv/bin/python /шлях/до/voice_assistant/gui.py"))

hl.window_rule({ match = { class = "Assistant" }, float = true, center = true, size = {400, 200} })
```

## Структура проєкту

| Файл | Призначення |
|---|---|
| `main.py` | пошук і виконання команд, термінальний режим |
| `listen.py` | запис із мікрофона та розпізнавання |
| `gui.py` | віконний інтерфейс |
| `commands.toml` | список команд |

## Плани

- [ ] Визначення тиші замість фіксованих 5 секунд
- [ ] Швидше відкриття вікна
- [ ] Більше команд
- [ ] Інтеграція ШІ