# 🔐 Aplicație pentru Criptare/Decriptare Text (Tema 14)

Această aplicație consolă (CLI) implementează diverși algoritmi de criptare clasici și moderni. Proiectul are ca scop înțelegerea conceptelor fundamentale de criptografie, manipularea caracterelor ASCII și analiza securității (inclusiv spargerea codurilor simple).

## 📝 Descriere și Funcționalități

**Ce face aplicația:**
* **Algoritmi Clasici:** Caesar, Vigenère, Substituție (alfabet aleator).
* **Encodare/Manipulare:** Base64, XOR.
* **Criptanaliză:** Atac prin forță brută (Brute Force) pentru Caesar și Analiza Frecvenței literelor.
* **Utilitare:** Generare de chei sigure, procesare directă a fișierelor text.

---

## 🚀 Exemple de Rulare și Comenzi

Mai jos sunt prezentate comenzile disponibile și capturi de ecran din timpul execuției.

### 1. Cifrul Caesar
Deplasează fiecare literă cu un număr fix de poziții (shift).

**Comenzi:**
```bash
# Criptare
python crypto_app.py encrypt "Hello World" --algo caesar --shift 5

# Decriptare
python crypto_app.py decrypt "Mjqqt Btwqi" --algo caesar --shift 5
```
![Exemplu Caesar](poza1.png)

### 2. Cifrul Vigenère
Folosește o cheie text pentru a decala caracterele, fiind mai sigur decât Caesar.

**Comandă:**
```bash
python crypto_app.py encrypt "SECRET MESSAGE" --algo vigenere --key "LAMA"
```
![Exemplu Vigenere](poza2.png)

### 3. Criptarea XOR
Aplică operația XOR la nivel de biți între mesaj și cheie.

**Comandă:**
```bash
python crypto_app.py encrypt "Parola123" --algo xor --key "Cheie"
```
![Exemplu XOR](poza3.png)

### 4. Codare Base64
Reprezentarea datelor binare (sau text) în format ASCII imprimabil.

**Comenzi:**
```bash
# Codare
python crypto_app.py encrypt "Mesaj de test" --algo base64

# Decodare
python crypto_app.py decrypt "TWVzYWogZGUgdGVzdA==" --algo base64
```
![Exemplu Base64](poza4.png)

### 5. Cifrul de Substituție
Generează un alfabet aleatoriu și înlocuiește literele.

**Comandă:**
```bash
python crypto_app.py encrypt "Hello" --algo substitution
```
![Exemplu Substituție](poza5.png)

### 6. Analiza Frecvenței
Analizează textul pentru a vedea cât de des apare fiecare caracter (util în criptanaliză).

**Comandă:**
```bash
python crypto_app.py encrypt "Text lung pentru testarea frecventei" --frequency
```
![Exemplu Frecvență](poza6.png)

### 7. Generare Chei
Generează o cheie aleatorie sigură de o lungime specificată.

**Comandă:**
```bash
python crypto_app.py --generate_key --length 24
```
![Exemplu KeyGen](poza7.png)

### 8. Atac Forță Brută (Brute Force)
Încearcă automat toate variantele de shift pentru a sparge un text criptat cu Caesar.

**Comandă:**
```bash
python crypto_app.py encrypt "Mjqqt" --algo caesar --brute_force
```

---

## 📂 Lucrul cu Fișiere

Aplicația permite citirea mesajului dintr-un fișier și salvarea rezultatului criptat/decriptat.

**Citire din fișier:**
```bash
python crypto_app.py encrypt --file intrare.txt --algo caesar --shift 3
```

**Salvare în fișier:**
```bash
python crypto_app.py encrypt "Salut" --algo caesar --shift 2 --output iesire.txt
```
## 🐋 Docker
* Pentru pull: docker pull iuliadalia/crypto-tool:v1
* Pentru a rula avem:
* 1. Criptare Caesar: docker run -it iuliadalia/crypto-tool:v1 encrypt "Hello World" --algo caesar --shift 5
* 2. Decriptare Caesar: docker run -it iuliadalia/crypto-tool:v1 decrypt "Mjqqt Btwqi" --algo caesar --shift 5
* 3. Criptare Vigenere: docker run -it iuliadalia/crypto-tool:v1 encrypt "SECRET MESSAGE" --algo vigenere --key "LAMA"
* 4. Criptare XOR: docker run -it iuliadalia/crypto-tool:v1 encrypt "Parola123" --algo xor --key "Cheie"
* 6. Decodare Base64: docker run -it iuliadalia/crypto-tool:v1 decrypt "TWVzYWogZGUgdGVzdA==" --algo base64
* 7. Criptare Substituție : docker run -it iuliadalia/crypto-tool:v1 encrypt "Hello" --algo substitution
* 8. Analiza Frecvenței: docker run -it iuliadalia/crypto-tool:v1 "Text lung pentru testarea frecventei" --frequency
* 9. Generare Cheie Sigură: docker run -it iuliadalia/crypto-tool:v1 --generate_key --length 24

---

## 💻 Cerințe
* Python 3.x
* Biblioteci standard (nu este necesară instalarea altor pachete cu pip).
