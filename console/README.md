# Word_Game (Russian)

Console Word_Game clone for Windows (`.exe`), inspired by **Wordle**. No Python needed. Russian only.

## Features

- 6 attempts
- Colored feedback: **Green** = right letter, right spot · **Yellow** = right letter, wrong spot · **Grey** = not in word
- Word list in `data/words.json`
- Stats per user in `data/records.json`
- Auto-creates `data/` on first run

## Requirements

- Windows
- ANSI-capable terminal (Windows Terminal, etc.)

## Usage

Run the `.exe`. On first launch it creates:
data/
├── records.json
└── words.json

text

Edit `words.json` to change the word list (5 letters, uppercase).

## How to Play

1. Enter a 5-letter Russian word.
2. You get colored feedback.
3. Guess within **6 attempts**.
4. Press `Enter` to exit.

## License

MIT License
