# 🎙️ Voice Assistant

**English** | [Українська](README.uk.md)

A voice and text assistant for Linux that runs commands in Ukrainian.
Speech is recognized **locally** with faster-whisper, so your audio is never sent anywhere.

## Features

- Voice and text commands in Ukrainian
- Fuzzy matching that forgives small recognition mistakes
- A small window using the colors of your current Caelestia theme
- Terminal mode without a GUI
- Custom commands via `commands.toml`

## Requirements

- Linux (tested on Arch Linux + Hyprland)
- Python 3.11 or newer
- Caelestia (the window takes its colors from it)
- A microphone

```bash
sudo pacman -S tk portaudio grim slurp swappy
```

Default commands use `foot` and `brave`.

## Installation

```bash
git clone https://github.com/mayhemGG1/voice_assistant.git
cd voice_assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

For fish: `source venv/bin/activate.fish`.

The Whisper `small` model is downloaded on first run, which requires an internet connection.

## Usage

```bash
python gui.py    # window mode
python main.py   # terminal mode
```

In the window, type a command and press `Enter`, or click the microphone button (records for 5 seconds). `Esc` closes the window.

In the terminal, an empty `Enter` turns on the microphone and `вихід` quits.

## Commands

| Command | Action |
|---|---|
| відкрий термінал (open terminal) | runs `foot` |
| відкрий браузер (open browser) | runs `brave` |
| зроби скріншот (take a screenshot) | captures a region and opens it in swappy |

To add your own command, put a line into `commands.toml`:

```toml
[commands]
"відкрий файли" = ["thunar"]
```

For better recognition, also add the new phrase to `initial_prompt` in `listen.py`.

## Hyprland keybind (Lua config)

Replace `/path/to` with your own path:

```lua
hl.bind("SUPER + A", hl.dsp.exec_cmd("/path/to/voice_assistant/venv/bin/python /path/to/voice_assistant/gui.py"))

hl.window_rule({ match = { class = "Assistant" }, float = true, center = true, size = {400, 200} })
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | finding and running commands, terminal mode |
| `listen.py` | recording and speech recognition |
| `gui.py` | window interface |
| `commands.toml` | list of commands |

## Roadmap

- [ ] Silence detection instead of a fixed 5 seconds
- [ ] Faster window startup
- [ ] More commands
- [ ] AI integration