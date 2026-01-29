import argparse
import string
import random
import base64
import os
from collections import Counter


ALPHABET = string.ascii_uppercase


def caesar_encrypt(text, shift):
    if shift is None: shift = 3
    result = ""
    for char in text:
        if char.upper() in ALPHABET:
            idx = ALPHABET.index(char.upper())
            new_char = ALPHABET[(idx + shift) % 26]
            result += new_char if char.isupper() else new_char.lower()
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    if shift is None: shift = 3
    return caesar_encrypt(text, -shift)

def caesar_bruteforce(text):
    print("\n--- Incercare forta bruta Caesar Cipher ---")
    for shift in range(26):
        decrypted = caesar_decrypt(text, shift)
        print(f"Shift {shift:2}: {decrypted}")


def vigenere_encrypt(text, key):
    if not key: return text
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.upper() in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)])
            idx = ALPHABET.index(char.upper())
            new_char = ALPHABET[(idx + shift) % 26]
            result += new_char if char.isupper() else new_char.lower()
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    if not key: return text
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.upper() in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)])
            idx = ALPHABET.index(char.upper())
            new_char = ALPHABET[(idx - shift) % 26]
            result += new_char if char.isupper() else new_char.lower()
            key_index += 1
        else:
            result += char
    return result


def generate_substitution_key():
    letters = list(ALPHABET)
    random.shuffle(letters)
    return "".join(letters)

def substitution_encrypt(text, key_string):
    map_dict = dict(zip(ALPHABET, key_string.upper()))
    result = ""
    for char in text:
        if char.upper() in ALPHABET:
            new_char = map_dict[char.upper()]
            result += new_char if char.isupper() else new_char.lower()
        else:
            result += char
    return result

def substitution_decrypt(text, key_string):
    map_dict = dict(zip(key_string.upper(), ALPHABET))
    result = ""
    for char in text:
        if char.upper() in ALPHABET:
            new_char = map_dict[char.upper()]
            result += new_char if char.isupper() else new_char.lower()
        else:
            result += char
    return result


def xor_cipher(text, key):
    if not key: return text
    return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))

def base64_encode(text):
    return base64.b64encode(text.encode()).decode()

def base64_decode(text):
    return base64.b64decode(text.encode()).decode()


def frequency_analysis(text):
    print("\n--- Analiza Frecventei ---")
    frequencies = Counter(filter(str.isalpha, text.upper()))
    total = sum(frequencies.values())
    if total == 0:
        print("Nu exista litere pentru analiza.")
        return
    for letter, count in frequencies.most_common():
        percentage = (count / total) * 100
        print(f"{letter}: {count} ({percentage:.2f}%)")

def generate_secure_key(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(description="Crypto App - Tool de Securitate")
    parser.add_argument("mode", nargs="?", choices=["encrypt", "decrypt"], help="Modul de lucru")
    parser.add_argument("text", nargs="?", help="Textul de procesat")
    parser.add_argument("--algo", choices=["caesar", "vigenere", "substitution", "xor", "base64"])
    parser.add_argument("--key", help="Cheia text (Vigenere, XOR, Substitution)")
    parser.add_argument("--shift", type=int, help="Deplasament (Caesar)")
    parser.add_argument("--file", help="Calea catre fisierul de intrare")
    parser.add_argument("--output", help="Calea catre fisierul de iesire")
    parser.add_argument("--brute_force", action="store_true", help="Atac forta bruta Caesar")
    parser.add_argument("--frequency", action="store_true", help="Analiza frecventei literelor")
    parser.add_argument("--generate_key", action="store_true", help="Genereaza o cheie sigura")
    parser.add_argument("--length", type=int, default=16)

    args = parser.parse_args()

    if args.generate_key:
        print(f"Cheie generata: {generate_secure_key(args.length)}")
        return

    input_text = args.text
    if args.file:
        if os.path.exists(args.file):
            with open(args.file, 'r', encoding='utf-8') as f:
                input_text = f.read()
        else:
            print(f"Eroare: Fisierul {args.file} nu exista.")
            return

    if not input_text and not args.generate_key:
        print("Eroare: Trebuie sa furnizezi un text sau un fisier.")
        return

    result = ""
    
    if args.brute_force and args.algo == "caesar":
        caesar_bruteforce(input_text)
        return

    if args.frequency:
        frequency_analysis(input_text)
        return

    if args.algo == "caesar":
        result = caesar_encrypt(input_text, args.shift) if args.mode == "encrypt" else caesar_decrypt(input_text, args.shift)
    elif args.algo == "vigenere":
        result = vigenere_encrypt(input_text, args.key) if args.mode == "encrypt" else vigenere_decrypt(input_text, args.key)
    elif args.algo == "substitution":
        if not args.key and args.mode == "encrypt":
            new_key = generate_substitution_key()
            print(f"Cheie de substitutie generata automat: {new_key}")
            result = substitution_encrypt(input_text, new_key)
        else:
            result = substitution_encrypt(input_text, args.key) if args.mode == "encrypt" else substitution_decrypt(input_text, args.key)
    elif args.algo == "xor":
        result = xor_cipher(input_text, args.key)
    elif args.algo == "base64":
        result = base64_encode(input_text) if args.mode == "encrypt" else base64_decode(input_text)
    else:
        print("Eroare: Specifica un algoritm valid folosind --algo")
        return

    print(f"\nRezultat ({args.mode}):\n{result}")
    
    if args.output:
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(result)
        print(f"\nSucces: Rezultatul a fost salvat in {args.output}")

if __name__ == "__main__":
    main()