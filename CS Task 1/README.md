# 🔐 Caesar Cipher

A professional desktop application for encrypting and decrypting text using the **Caesar Cipher** algorithm, built with Python and Tkinter.

> Internship Project — SkillCraft Technology

---

## ✨ Features

| Feature | Description |
|---|---|
| **Encrypt** | Shift every letter forward by a chosen value (1–25) |
| **Decrypt** | Recover original text using the same shift |
| **Brute Force** | View all 25 possible decryptions when the shift is unknown |
| **Cipher Map** | Live A→Z substitution chart that updates with every slider move |
| **Copy Output** | One-click copy of any result to clipboard |
| **Clean GUI** | Dark-themed Tkinter interface — no third-party GUI libraries required |

---

## 📁 Project Structure

```
caesar_cipher_project/
│
├── app.py              # GUI entry point — run this to launch the app
├── requirements.txt    # Dev dependencies (pytest)
│
├── src/
│   └── cipher.py       # Core cipher logic (pure functions, no GUI dependency)
│
└── tests/
    └── test_cipher.py  # Unit tests (pytest)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- Tkinter (ships with the Python standard library)

> **Linux users:** if Tkinter is missing, install it with:
> ```bash
> sudo apt install python3-tk
> ```

### Run the Application

```bash
git clone https://github.com/your-username/caesar-cipher.git
cd caesar-cipher
python app.py
```

### Run the Tests

```bash
pip install -r requirements.txt
python -m pytest tests/ -v
```

---

## 🧠 How It Works

The Caesar Cipher is a **substitution cipher** where each letter in the plain text is replaced by a letter a fixed number of positions along the alphabet.

```
Plain:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Cipher:  D E F G H I J K L M N O P Q R S T U V W X Y Z A B C
                                                (shift = 3)
```

- **Encryption:** `E(x) = (x + shift) mod 26`
- **Decryption:** `D(x) = (x − shift) mod 26`
- Non-alphabetic characters (spaces, digits, punctuation) are **preserved unchanged**.

---

## 🖥️ Screenshots

> Launch the app with `python app.py` to see the interface.

**Main window** — input panel, shift slider, encrypt/decrypt/brute-force actions, live cipher map.

**Brute Force window** — scrollable list of all 25 shift candidates with individual copy buttons.

---

## 🛠️ Tech Stack

- **Language:** Python 3.9+
- **GUI:** Tkinter (standard library)
- **Testing:** pytest

---

## 📄 License

This project is licensed under the MIT License.

---

*Built as part of an internship at **SkillCraft Technology**.*
