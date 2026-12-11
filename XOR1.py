
# Single-byte XOR Decryption Tool

# Accept XOR key from the user
key = int(input("Enter XOR key: "))

# Validate the key
if key < 0 or key > 255:
    print("Error: Key must be between 0 and 255.")
    exit()

# Accept encrypted ciphertext in hexadecimal format
ciphertext_hex = input("Enter ciphertext (HEX): ")

try:
    # Convert hexadecimal string into bytes
    ciphertext = bytes.fromhex(ciphertext_hex)

    # Perform XOR decryption
    decrypted = bytes(byte ^ key for byte in ciphertext)

    # Display decrypted plaintext
    print("Decrypted message:", decrypted.decode("utf-8"))

except ValueError:
    print("Error: Invalid hexadecimal ciphertext.")

except UnicodeDecodeError:
    print("Error: Decrypted data is not valid UTF-8.")
