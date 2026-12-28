import subprocess
from pathlib import Path
import tomllib
from listen import listen
import difflib


def load_commands():
    path = Path(__file__).with_name("commands.toml")
    with open(path, "rb") as f:
        data = tomllib.load(f)
    return data["commands"]

def clean(text):
    return text.strip("!?., ").lower()

def find_command(text):
    matches = difflib.get_close_matches(text, COMMANDS, n=1, cutoff=0.7)
    if not matches:
        return None
    return COMMANDS[matches[0]]

def execute(command):
    try:
        subprocess.Popen(command, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, start_new_session=True)
    except FileNotFoundError:
        print(f"Не вдалося запустити: {command[0]}")
COMMANDS = load_commands()

def main():
    while True:
        text = input("Напиши команду або натисни Enter: ")
        if not text:
            text = listen()
        text = clean(text)
        print(repr(text))
        command = find_command(text)
        if text == "вихід":
            break
        if command is None:
            print("Команду не знайдено")
        else:
            execute(command)
        
if __name__ == "__main__":
    main()