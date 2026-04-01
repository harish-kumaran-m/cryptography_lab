import string

ALPHABET = string.ascii_uppercase

# ================= CAESAR CIPHER =================
def caesar_cipher(text, key):
    text = text.upper()
    result = ""
    steps = []
    print("\n====== CAESAR CIPHER ======")
    print("Shift Key:", key)

    for ch in text:
        if ch in ALPHABET:
            old = ALPHABET.index(ch)
            new = (old + key) % 26
            result += ALPHABET[new]
            step = f"{ch} → {old} → {new} → {ALPHABET[new]}"
            steps.append(step)
            print(step)
        else:
            result += ch
    return result


# ================= PLAYFAIR CIPHER =================
def generate_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    for c in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c not in matrix:
            matrix.append(c)
    return matrix


def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = "".join(filter(str.isalpha, text))
    res = ""
    i = 0
    while i < len(text):
        res += text[i]
        if i + 1 < len(text) and text[i] == text[i + 1]:
            res += "X"
            i += 1
        else:
            i += 2
    if len(res) % 2 != 0:
        res += "X"
    return res


def playfair_cipher(text, key, encrypt=True):
    matrix = generate_matrix(key)
    text = prepare_text(text)
    result = ""

    print("\n====== PLAYFAIR CIPHER ======")
    print("Key Matrix:")
    for i in range(0, 25, 5):
        print(matrix[i:i + 5])

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        ia, ib = matrix.index(a), matrix.index(b)
        r1, c1 = divmod(ia, 5)
        r2, c2 = divmod(ib, 5)

        if r1 == r2:
            c1 = (c1 + (1 if encrypt else -1)) % 5
            c2 = (c2 + (1 if encrypt else -1)) % 5
        elif c1 == c2:
            r1 = (r1 + (1 if encrypt else -1)) % 5
            r2 = (r2 + (1 if encrypt else -1)) % 5
        else:
            c1, c2 = c2, c1

        x = matrix[r1 * 5 + c1]
        y = matrix[r2 * 5 + c2]
        result += x + y
        print(f"{a}{b} → {x}{y}")
    return result


# ================= HILL CIPHER =================
def hill_encrypt(text, key):
    k = list(map(int, key.split()))
    text = "".join(filter(str.isalpha, text.upper()))

    if len(text) % 2 != 0:
        text += "X"

    result = ""

    print("\n====== HILL CIPHER ======")
    print("Key Matrix:")
    print(k[0], k[1])
    print(k[2], k[3])

    for i in range(0, len(text), 2):
        x = ALPHABET.index(text[i])
        y = ALPHABET.index(text[i + 1])

        c1 = (k[0] * x + k[1] * y) % 26
        c2 = (k[2] * x + k[3] * y) % 26

        result += ALPHABET[c1] + ALPHABET[c2]

        print(f"({x},{y}) → {ALPHABET[c1]}{ALPHABET[c2]}")

    return result


# ================= MAIN PROGRAM =================
def main():
    print("===== CRYPTOGRAPHY TOOL =====")
    print("1. Caesar Cipher")
    print("2. Playfair Cipher")
    print("3. Hill Cipher")

    choice = input("Enter your choice (1/2/3): ")

    text = input("Enter text: ")

    if choice == "1":
        key = int(input("Enter shift key: "))
        result = caesar_cipher(text, key)

    elif choice == "2":
        key = input("Enter key: ")
        result = playfair_cipher(text, key)

    elif choice == "3":
        key = input("Enter 4 numbers (matrix 2x2): ")
        result = hill_encrypt(text, key)

    else:
        print("Invalid choice!")
        return

    print("\nFinal Output:", result)


if __name__ == "__main__":
    main()