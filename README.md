# Cryptography Desktop Application

A educational desktop application demonstrating the implementation of classical and modern encryption algorithms using Python and Tkinter.

## Project Overview

This application provides a clean, simple, and functional graphical user interface for encrypting and decrypting text using eight different cryptographic algorithms. The focus is on understanding cryptographic algorithms through custom implementations without relying on external cryptography libraries.

## Supported Algorithms

1. **Caesar Cipher** - Shifts each letter by a fixed number of positions
2. **Monoalphabetic Cipher** - Uses a substitution alphabet for letter replacement
3. **Playfair Cipher** - Encrypts pairs of letters using a 5x5 grid
4. **Vigenère Cipher** - Uses a repeating keyword to shift letters
5. **Autokey Cipher** - Similar to Vigenère but uses plaintext as part of the key
6. **Rail Fence Cipher** - Arranges text in a zigzag pattern across multiple rails
7. **Row Transposition Cipher** - Rearranges columns based on a numeric key
8. **DES** - Data Encryption Standard (64-bit block cipher with 56-bit key)

## Requirements

- Python 3.6 or higher
- Tkinter (usually included with Python)

## How to Run the Application

### Windows:

```bash
cd crypto_app
python main.py
```

### Linux/Mac:

```bash
cd crypto_app
python3 main.py
```

## Algorithm Key Requirements

| Algorithm                | Key Type           | Example                      |
| ------------------------ | ------------------ | ---------------------------- |
| Caesar Cipher            | Integer shift      | `3`                          |
| Monoalphabetic Cipher    | 26-letter alphabet | `BCDEFGHIJKLMNOPQRSTUVWXYZA` |
| Playfair Cipher          | Keyword            | `SECRET`                     |
| Vigenère Cipher          | Keyword            | `KEY`                        |
| Autokey Cipher           | Keyword            | `KEY`                        |
| Rail Fence Cipher        | Number of rails    | `3`                          |
| Row Transposition Cipher | Numeric sequence   | `4312567`                    |
| DES                      | 8-character key    | `PASSWORD`                   |

## User Workflow

1. Select an encryption algorithm from the dropdown menu
2. Choose the operation (Encrypt or Decrypt)
3. Enter the input text in the "Input Text" field
4. Enter the encryption key in the "Key" field
5. Click the "Process" button
6. The result will appear in the "Output" field
7. Use "Clear All" to reset all fields

## Project Structure

```
crypto_app/
├── main.py                    # Main entry point
├── gui/
│   ├── __init__.py
│   └── main_window.py         # Tkinter GUI implementation
├── algorithms/
│   ├── __init__.py
│   ├── caesar.py              # Caesar Cipher implementation
│   ├── monoalphabetic.py      # Monoalphabetic Cipher implementation
│   ├── playfair.py            # Playfair Cipher implementation
│   ├── vigenere.py            # Vigenère Cipher implementation
│   ├── autokey.py             # Autokey Cipher implementation
│   ├── rail_fence.py          # Rail Fence Cipher implementation
│   ├── row_transposition.py   # Row Transposition Cipher implementation
│   └── des.py                 # DES implementation
└── README.md                  # This file
```

## Implementation Notes

- All encryption and decryption logic is implemented manually from scratch without using external cryptography libraries
- Each algorithm is implemented as a separate class with `encrypt()` and `decrypt()` methods
- The GUI uses Tkinter for simplicity and portability
- Input validation is minimal, focusing on algorithm correctness
- The code is designed to be readable and suitable for educational purposes

## Features

- **Simple and Clean Interface** - Easy to use for students and instructors
- **Multiple Algorithms** - Eight different cryptographic algorithms
- **Educational Focus** - Clear comments and straightforward implementations
- **Object-Oriented Design** - Each algorithm as a separate class
- **Real-time Key Hints** - Hints provided for each algorithm's key format
- **Text Box Support** - Input and output areas support multiline text

## Testing

You can test the application by:

1. Selecting an algorithm
2. Entering plaintext in the Input Text field
3. Entering a key
4. Clicking "Process" to encrypt
5. Selecting "Decrypt" operation
6. Copying the encrypted output as the new input
7. Using the same key to decrypt and verify you get the original text

## Limitations and Future Enhancements

- Minimal input validation (focus on algorithm correctness)
- DES is a simplified implementation suitable for educational purposes
- No support for file encryption/decryption
- No support for key generation or validation
- No support for multiple blocks with CBC mode

## Educational Purpose

This application is designed for students and instructors to understand cryptographic algorithms through hands-on implementation. It demonstrates:

- Substitution ciphers (Caesar, Monoalphabetic)
- Polygraphic ciphers (Playfair)
- Polyalphabetic ciphers (Vigenère, Autokey)
- Transposition ciphers (Rail Fence, Row Transposition)
- Block ciphers (DES)

## Author and License

Created as an educational project for demonstrating cryptographic algorithm implementations.
