"""
Implementare Cifrul Playfair - Criptare și Decriptare
Student: Stan Ioana Denisa
Disciplina: Criptografie

Acest program implementează cifrul Playfair pentru criptarea și decriptarea
mesajelor text folosind o cheie definită de utilizator.
"""

import unicodedata


def transliterate_diacritics(text):
    """
    Transliterează caracterele cu diacritice în echivalentele lor ASCII.
    Exemplu: ă → a, ț → t, î → i, etc.
    """
    normalized = unicodedata.normalize('NFD', text)
    ascii_text = ''.join(
        char for char in normalized
        if unicodedata.category(char) != 'Mn'
    )
    return ascii_text


def clean_key(key):
    """
    Curăță și procesează cheia pentru generarea tablei Playfair.
    
    Pași:
    1. Transliterează diacriticele
    2. Convertește la majuscule
    3. Păstrează doar literele alfabetice
    4. Înlocuiește J cu I
    5. Elimină duplicatele, păstrând prima apariție
    """
   
    key = transliterate_diacritics(key).upper()
    key = ''.join(char for char in key if char.isalpha())
    key = key.replace('J', 'I')
    seen = set()
    cleaned_key = []
    for char in key:
        if char not in seen:
            seen.add(char)
            cleaned_key.append(char)
    
    return ''.join(cleaned_key)

def generate_playfair_table(key):
    """
    Generează matricea Playfair 5x5 din cheia dată.
    
    Procesul:
    1. Se curăță cheia
    2. Se adaugă literele cheii în matrice
    3. Se completează cu restul alfabetului (fără J)
    """
    cleaned_key = clean_key(key)
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    table_string = cleaned_key
    for char in alphabet:
        if char not in table_string:
            table_string += char
    table = []
    for i in range(5):
        row = list(table_string[i * 5:(i + 1) * 5])
        table.append(row)
    
    return table


def display_table(table):
    """
    Afișează tabla Playfair într-un format vizual plăcut.
    """
    print("\n╔═══════════════════════╗")
    print("║   TABLA PLAYFAIR      ║")
    print("╠═══╦═══╦═══╦═══╦═══════╣")
    
    for i, row in enumerate(table):
        row_str = " ║ ".join(row)
        print(f"║ {row_str} ║")
        if i < 4:
            print("╠───┼───┼───┼───┼───────╣")
    
    print("╚═══╩═══╩═══╩═══╩═══════╝\n")


def find_position(table, char):
    """
    Găsește poziția (rând, coloană) a unui caracter în tabla Playfair.
    """
    for i, row in enumerate(table):
        for j, cell in enumerate(row):
            if cell == char:
                return (i, j)
    return None


def preprocess_text(text):
    """
    Preprocesează textul pentru criptare conform regulilor Playfair.
    
    Pași:
    1. Transliterează diacriticele
    2. Convertește la majuscule
    3. Elimină caracterele non-alfabetice
    4. Înlocuiește J cu I
    5. Formează digrame cu regulile speciale
    """
    text = transliterate_diacritics(text).upper()
    text = ''.join(char for char in text if char.isalpha())
    text = text.replace('J', 'I')
    
    return text


def create_digrams(text):
    """
    Împarte textul în digrame (perechi de câte 2 litere).
    
    Reguli speciale:
    - Dacă două litere consecutive sunt identice, se inserează X între ele
    - Dacă ambele litere sunt X, se folosește Z în loc de X
    - Dacă textul are lungime impară, se adaugă X la final (sau Z dacă ultima e X)
    """
    digrams = []
    i = 0
    
    while i < len(text):
    
        first = text[i]
        
        if i + 1 < len(text):
            second = text[i + 1]
            if first == second:
                if first == 'X':
                    digrams.append(first + 'Z')
                else:
                    digrams.append(first + 'X')
                i += 1  
            else:
                digrams.append(first + second)
                i += 2 
        else:
            if first == 'X':
                digrams.append(first + 'Z')
            else:
                digrams.append(first + 'X')
            i += 1
    
    return digrams


def encrypt_digram(table, digram):
    """
    Criptează o singură digramă folosind regulile Playfair.
    
    Reguli:
    1. Aceeași linie → deplasare la dreapta (circular)
    2. Aceeași coloană → deplasare în jos (circular)
    3. Dreptunghi → schimb de coloane pe același rând
    """
    pos1 = find_position(table, digram[0])
    pos2 = find_position(table, digram[1])
    
    row1, col1 = pos1
    row2, col2 = pos2
    
    if row1 == row2:
        new_col1 = (col1 + 1) % 5
        new_col2 = (col2 + 1) % 5
        return table[row1][new_col1] + table[row2][new_col2]
    
    elif col1 == col2:
        new_row1 = (row1 + 1) % 5
        new_row2 = (row2 + 1) % 5
        return table[new_row1][col1] + table[new_row2][col2]
    
    else:
        return table[row1][col2] + table[row2][col1]


def decrypt_digram(table, digram):
    """
    Decriptează o singură digramă folosind regulile inverse Playfair.
    
    Reguli:
    1. Aceeași linie → deplasare la stânga (circular)
    2. Aceeași coloană → deplasare în sus (circular)
    3. Dreptunghi → schimb de coloane pe același rând (identic cu criptarea)
    """
    pos1 = find_position(table, digram[0])
    pos2 = find_position(table, digram[1])
    
    row1, col1 = pos1
    row2, col2 = pos2
    
    if row1 == row2:
        new_col1 = (col1 - 1) % 5
        new_col2 = (col2 - 1) % 5
        return table[row1][new_col1] + table[row2][new_col2]
    
    elif col1 == col2:
        new_row1 = (row1 - 1) % 5
        new_row2 = (row2 - 1) % 5
        return table[new_row1][col1] + table[new_row2][col2]
    
    else:
        return table[row1][col2] + table[row2][col1]


def encrypt(table, plaintext):
    """
    Criptează un mesaj complet folosind cifrul Playfair.
    
    Returnează: (text_criptat, lista_digrame_originale, lista_digrame_criptate)
    """
    processed = preprocess_text(plaintext)
    digrams = create_digrams(processed)
    encrypted_digrams = []
    for digram in digrams:
        encrypted_digrams.append(encrypt_digram(table, digram))
    ciphertext = ''.join(encrypted_digrams)
    
    return ciphertext, digrams, encrypted_digrams


def decrypt(table, ciphertext):
    """
    Decriptează un mesaj criptat folosind cifrul Playfair.
    
    Returnează: (text_decriptat, lista_digrame_criptate, lista_digrame_decriptate)
    """
    processed = preprocess_text(ciphertext)
    digrams = [processed[i:i+2] for i in range(0, len(processed), 2)]
    decrypted_digrams = []
    for digram in digrams:
        if len(digram) == 2:
            decrypted_digrams.append(decrypt_digram(table, digram))
    plaintext = ''.join(decrypted_digrams)
    
    return plaintext, digrams, decrypted_digrams


def display_digrams(digrams, label="Digrame"):
    """
    Afișează lista de digrame într-un format vizual.
    """
    print(f"\n{label}:")
    print(" | ".join(digrams))
    print(f"Total: {len(digrams)} digrame")


def run_tests():
    """
    Rulează testele obligatorii din cerințe pentru verificare.
    """
    print("\n" + "=" * 60)
    print("TESTE DE VERIFICARE")
    print("=" * 60)
    print("\n--- Test 1: Mesaj standard ---")
    key1 = "PLAYFAIR"
    plaintext1 = "HIDETHEGOLDINTHETREESTUMP"
    expected1 = "EBIMQMGHVRIRONKGODKUKNNZEF"
    
    table1 = generate_playfair_table(key1)
    result1, _, _ = encrypt(table1, plaintext1)
    
    print(f"Cheie: {key1}")
    print(f"Text clar: {plaintext1}")
    print(f"Rezultat: {result1}")
    print(f"Așteptat: {expected1}")
    print(f"Status: {'✓ CORECT' if result1 == expected1 else '✗ INCORECT'}")
    print("\n--- Test 2: Mesaj ABX ---")
    text2 = "ABX"
    processed2 = preprocess_text(text2)
    digrams2 = create_digrams(processed2)
    expected_digrams2 = ["AB", "XZ"]
    
    print(f"Text: {text2}")
    print(f"Digrame: {digrams2}")
    print(f"Așteptat: {expected_digrams2}")
    print(f"Status: {'✓ CORECT' if digrams2 == expected_digrams2 else '✗ INCORECT'}")
    print("\n--- Test 3: Caracter singur X ---")
    text3 = "X"
    processed3 = preprocess_text(text3)
    digrams3 = create_digrams(processed3)
    expected_digrams3 = ["XZ"]
    
    print(f"Text: {text3}")
    print(f"Digrame: {digrams3}")
    print(f"Așteptat: {expected_digrams3}")
    print(f"Status: {'✓ CORECT' if digrams3 == expected_digrams3 else '✗ INCORECT'}")
    
    # Test 4: Mesaj cu litere duble
    print("\n--- Test 4: HELLO cu litere duble ---")
    text4 = "HELLO"
    processed4 = preprocess_text(text4)
    digrams4 = create_digrams(processed4)
    expected_digrams4 = ["HE", "LX", "LO"]
    
    print(f"Text: {text4}")
    print(f"Digrame: {digrams4}")
    print(f"Așteptat: {expected_digrams4}")
    print(f"Status: {'✓ CORECT' if digrams4 == expected_digrams4 else '✗ INCORECT'}")
    
    print("\n" + "=" * 60)


def main():
    """
    Funcția principală - interfața în linie de comandă.
    """
    print("=" * 60)
    print("       CIFRUL PLAYFAIR - CRIPTARE ȘI DECRIPTARE")
    print("=" * 60)
    
    while True:
        print("\nMENIU PRINCIPAL:")
        print("1. Criptare mesaj")
        print("2. Decriptare mesaj")
        print("3. Rulare teste de verificare")
        print("4. Ieșire")
        
        choice = input("\nAlegeți opțiunea (1-4): ").strip()
        
        if choice == '1':
            print("\n--- CRIPTARE ---")
            key = input("Introduceți cheia: ")
            
            if not key.strip():
                print("Eroare: Cheia nu poate fi goală!")
                continue
            table = generate_playfair_table(key)
            print(f"\nCheie curățată: {clean_key(key)}")
            display_table(table)
            
            message = input("Introduceți mesajul de criptat: ")
            
            if not message.strip():
                print("Eroare: Mesajul nu poate fi gol!")
                continue
            ciphertext, original_digrams, encrypted_digrams = encrypt(table, message)
            print("\n" + "-" * 40)
            print("REZULTATE CRIPTARE:")
            print("-" * 40)
            print(f"Text original: {message}")
            print(f"Text preprocesat: {preprocess_text(message)}")
            display_digrams(original_digrams, "Digrame originale")
            display_digrams(encrypted_digrams, "Digrame criptate")
            print(f"\n>>> TEXT CRIPTAT: {ciphertext}")
            
        elif choice == '2':
            print("\n--- DECRIPTARE ---")
            key = input("Introduceți cheia: ")
            
            if not key.strip():
                print("Eroare: Cheia nu poate fi goală!")
                continue
            
            table = generate_playfair_table(key)
            print(f"\nCheie curățată: {clean_key(key)}")
            display_table(table)
            
            ciphertext = input("Introduceți mesajul de decriptat: ")
            
            if not ciphertext.strip():
                print("Eroare: Mesajul nu poate fi gol!")
                continue
            
            plaintext, cipher_digrams, decrypted_digrams = decrypt(table, ciphertext)
            
            print("\n" + "-" * 40)
            print("REZULTATE DECRIPTARE:")
            print("-" * 40)
            print(f"Text criptat: {ciphertext}")
            display_digrams(cipher_digrams, "Digrame criptate")
            display_digrams(decrypted_digrams, "Digrame decriptate")
            print(f"\n>>> TEXT DECRIPTAT: {plaintext}")
            print("\nNotă: Textul decriptat poate conține caractere de padding (X sau Z)")
            print("care au fost adăugate în timpul criptării.")
            
        elif choice == '3':
            run_tests()
            
        elif choice == '4':
            print("\nLa revedere!")
            break
            
        else:
            print("Opțiune invalidă! Alegeți 1, 2, 3 sau 4.")


if __name__ == "__main__":
    main()
