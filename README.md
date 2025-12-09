# Cifrul Playfair - Criptare și Decriptare

Implementare în Python a cifrului Playfair pentru criptarea și decriptarea mesajelor text.

## Descriere

Cifrul Playfair este un cifru de substituție digramică inventat în 1854. Acest program implementează algoritmul complet, incluzând:

- Generarea tablei Playfair 5×5 din orice cheie
- Preprocesarea textului (transliterare diacritice, conversie majuscule, J→I)
- Formarea digramelor cu reguli speciale
- Criptare și decriptare bidirecțională

## Cerințe

- Python 3.6+
- Nu necesită biblioteci externe (doar `unicodedata` din biblioteca standard)

## Instalare și Rulare

```bash
# Clonare repository
git clone [URL_REPOSITORY]
cd playfair-cipher

# Rulare program
python3 playfair_cipher.py
```

## Utilizare

Programul oferă un meniu interactiv cu 4 opțiuni:

```
MENIU PRINCIPAL:
1. Criptare mesaj
2. Decriptare mesaj
3. Rulare teste de verificare
4. Ieșire
```

### Exemplu Criptare

```
Cheie: PLAYFAIR
Text clar: HIDETHEGOLDINTHETREESTUMP
Text criptat: EBIMQMGHVRIRONKGODKUKNNZEF
```

### Exemplu Decriptare

```
Cheie: PLAYFAIR
Text criptat: EBIMQMGHVRIRONKGODKUKNNZEF
Text decriptat: HIDETHEGOLDINTHETREESTUMPX
```

## Algoritm

### Generarea Tablei Playfair

1. Se curăță cheia (majuscule, doar litere, J→I)
2. Se elimină duplicatele
3. Se completează cu restul alfabetului (fără J)
4. Se formează matricea 5×5

Exemplu pentru cheia `PLAYFAIR`:

```
P L A Y F
I R B C D
E G H K M
N O Q S T
U V W X Z
```

### Reguli Digrame

- Litere identice consecutive → se inserează X între ele (HELLO → HE LX LO)
- Cazul XX → se folosește Z în loc de X
- Lungime impară → se adaugă X la final (sau Z dacă ultima e X)

### Reguli Criptare/Decriptare

| Situație | Criptare | Decriptare |
|----------|----------|------------|
| Aceeași linie | Dreapta (circular) | Stânga (circular) |
| Aceeași coloană | Jos (circular) | Sus (circular) |
| Dreptunghi | Schimb coloane | Schimb coloane |

## Structura Proiectului

```
playfair-cipher/
├── playfair_cipher.py    # Codul sursă principal
└── README.md             # Documentație
```

## Funcții Principale

| Funcție | Descriere |
|---------|-----------|
| `generate_playfair_table(key)` | Generează matricea 5×5 |
| `preprocess_text(text)` | Preprocesează textul de intrare |
| `create_digrams(text)` | Împarte textul în digrame |
| `encrypt(table, plaintext)` | Criptează mesajul |
| `decrypt(table, ciphertext)` | Decriptează mesajul |
| `run_tests()` | Rulează testele de verificare |

## Teste

Programul include teste automate (opțiunea 3) care verifică:

1. ✓ Mesaj standard: `HIDETHEGOLDINTHETREESTUMP` → `EBIMQMGHVRIRONKGODKUKNNZEF`
2. ✓ Mesaj ABX → digrame: AB, XZ
3. ✓ Caracter singur X → digrama: XZ
4. ✓ Litere duble HELLO → digrame: HE, LX, LO

## Autor

Stan Ioana Denisa

## Licență

Proiect academic - Unitbv
