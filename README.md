# Password Manager 

A local CLI password manager built with python. 
Passwords are AES encrypted using a master password - nothing is stored in plaintext.


## Setup
```bash
pip install cryptography
python main.py
```
## Usage
On launch, the user will be prompted for a master password.
This password derives the encryption key for the vault.

## Features
- Entries are organized by category (School, Business, Personal, or custom)
- AES encryption via master password
- SQLite local storage 
- Search entries by website name
- Password generator with custom length built into entry creation
- add, view, and delete entries

## Project Structure
```
password_manager/
├── main.py         # CLI interface and menu
├── crypto.py       # Encryption, key derivation, password generator
├── database.py     # SQLite read/write/search
├── vault.db        # Your encrypted vault (local only, gitignored)
├── salt.bin        # Encryption salt (local only, gitignored)
└── README.md
```

## Security Note
- `vault.db` and `salt.bin` are gitignored and never pushed to GitHub
- Encryption uses AES via the `cryptography` library with PBKDF2 key derivation
- Generated passwords guarantee uppercase, lowercase, digit, and special character
- Master password is never stored — only used to derive the encryption key


## Dependencies
- [`cryptography`](https://pypi.org/project/cryptography/)
- `sqlite3`, `getpass`, `random`, `string` — all Python standard library