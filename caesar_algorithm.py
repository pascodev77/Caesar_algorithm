def caesar(text, shift):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base +shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)

def main():
    message = input("Enter the message to encrypt: ")

    while True:
        try:
            shift = int(input("Enter the shift key (integer): "))
            break
        except ValueError:
            print("Please enter a valid integer")

    cipher = caesar(message, shift)
    print(f"Encrypted message: {cipher}")

    answer = input("Do you want to decrypt the cipher? (Yes/No): ").strip().lower()
    if answer in ("yes", "y"):
        decrypted = caesar(cipher, -shift)
        print (f"Decrypted message {decrypted}")
    else:
        print("Decryption skipped.")

if __name__ == "__main__":
    main()
