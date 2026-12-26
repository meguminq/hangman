import random
import requests
import string
import customtkinter as ctk
from pathlib import Path

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

HANGMAN_SPRITES = {
    0: "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    1: "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    2: "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    3: "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    4: "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    5: "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    6: "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
}

WORDS_FILE = Path(__file__).parent / "words.txt"

DIFFICULTY_SETTINGS = {
    "Easy": {"type": "noun", "minLength": 4, "maxLength": 6},
    "Medium": {"type": "noun", "minLength": 7, "maxLength": 9},
    "Hard": {"type": "noun", "minLength": 10, "maxLength": 12}   
}

def load_fallback_words():
    try:
        with open(WORDS_FILE, encoding="utf-8") as f:
            return [line.strip().lower() for line in f if line.strip().isalpha()]
    except FileNotFoundError:
        return ["python", "guitar", "planet"]

FALLBACK_WORDS = load_fallback_words()

def get_random_word(mode="Medium"):
    query_params = DIFFICULTY_SETTINGS.get(mode, DIFFICULTY_SETTINGS["Medium"])
    min_len = query_params["minLength"]
    max_len = query_params["maxLength"]
    candidates = [w for w in FALLBACK_WORDS if min_len <= len(w) <= max_len]
    try:
        res = requests.get("https://randomapi.dev/api/words", params=query_params, timeout=3)
        if res.status_code == 200:
            return res.json()["data"][0]["word"].lower()
    except Exception as e:
        print(f'network error: {e}')
    
    return random.choice(candidates or FALLBACK_WORDS)

def lock_keyboard():
    for btn in letter_buttons.values():
        btn.configure(state="disabled")

def refresh_screen():
    sprite_lable.configure(text=HANGMAN_SPRITES[mistakes])
    
    masked_word = " ".join(
        ch.upper() if ch in guessed_letter else "_"
        for ch in secret_word
    )
    word_lable.configure(text=masked_word)
    
    if all(ch in guessed_letter for ch in secret_word):
        status_lable.configure(text="Wictory!", text_color="#4caf50")
        lock_keyboard()
    elif mistakes >= max_mistakes:
        status_lable.configure(text=f"Lose! word: {secret_word.upper()}", text_color="#ef5350")
        lock_keyboard()
    else:
        left = max_mistakes - mistakes
        status_lable.configure(text=f"attempts left: {left}", text_color="white")

def start_new_game(mode="Medium"):
    global secret_word, mistakes
    
    secret_word = get_random_word(mode)
    guessed_letter.clear()
    mistakes = 0
    
    for btn in letter_buttons.values():
        btn.configure(state="normal", fg_color=["#3B8ED0", "#1F6AA5"])
    
    refresh_screen()

def check_letter(letter):
    global mistakes
    
    btn = letter_buttons[letter]
    btn.configure(state="disabled")
    
    if letter in secret_word:
        guessed_letter.add(letter)
        btn.configure(fg_color="#2e7d32")
    else:
        mistakes += 1
        btn.configure(fg_color="#c62828")
    
    refresh_screen()

secret_word = ""
guessed_letter = set()
mistakes = 0
max_mistakes = 6
letter_buttons = {}

app = ctk.CTk()
app.title("hangman")
app.geometry("600x650")
app.resizable(False, False)

menu_frame = ctk.CTkFrame(app)
menu_frame.pack(pady=15, padx=20, fill="x")

for mode in DIFFICULTY_SETTINGS:
    btn = ctk.CTkButton(
        menu_frame,
        text=mode,
        width=120,
        command=lambda m=mode: start_new_game(m)
    )
    btn.pack(side="left", expand=True, padx=10, pady=10)
    
sprite_lable = ctk.CTkLabel(
    app,
    text=HANGMAN_SPRITES[0],
    font=("Courier New", 24, "bold"),
    justify="left"
)
sprite_lable.pack(pady=10)

word_lable = ctk.CTkLabel(app, text="_ _ _ _ _", font=("Consolas", 32, "bold"))
word_lable.pack(pady=15)
status_lable = ctk.CTkLabel(app, text="choose diff to start", font=("Arial", 16))
status_lable.pack(pady=5)

keyboard_frame = ctk.CTkFrame(app, fg_color="transparent")
keyboard_frame.pack(pady=15)

for index, char in enumerate(string.ascii_lowercase):
    btn = ctk.CTkButton(
        keyboard_frame,
        text=char.upper(),
        width=42,
        height=42,
        font=("Arial", 15, "bold"),
        command=lambda c=char: check_letter(c)
    )
    btn.grid(row=index // 9, column=index % 9, padx=4, pady=4)
    letter_buttons[char] = btn

start_new_game("Medium")
app.mainloop()


