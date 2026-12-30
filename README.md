# Image Steganography and Encryption

A Python application that combines classical cryptography and image steganography to protect confidential messages by encrypting and hiding them inside images.

## Project Overview

The application allows users to encrypt a secret message using a selected algorithm and hide it inside an image. It also supports extracting and decrypting hidden messages using the correct key.

## Encryption Algorithms

- **Caesar Cipher:** Letter substitution using a fixed shift.
- **Vigenère Cipher:** Polyalphabetic substitution using a repeated keyword.
- **Playfair Cipher:** Digraph encryption using a 5×5 key matrix.

## Steganography

The application uses the **Least Significant Bit (LSB)** technique to hide encrypted messages inside images.

## Main Features

- Load an image.
- Enter a secret message and encryption key.
- Select a cryptographic algorithm.
- Encrypt and hide messages inside images.
- Extract and decrypt hidden messages.
- Graphical user interface.

## Technologies

- Python
- Tkinter
- Pillow (PIL)
- LSB Steganography

## How It Works

**Encryption and Hiding:**
1. Select an encryption algorithm.
2. Encrypt the message using a secret key.
3. Add a message signature and length header.
4. Hide the encrypted message inside the image using LSB.

**Extraction and Decryption:**
1. Read the image's LSB data.
2. Verify the message signature.
3. Extract the hidden message.
4. Decrypt it using the correct algorithm and key.

## Project Structure

```text
project/
├── main.py
├── cesar.py
├── vigenere.py
└── playfair.py
```

## Installation

```bash
git clone <repository-url>
cd <project-folder>
pip install pillow
```

## Run the Application

```bash
python main.py
```

