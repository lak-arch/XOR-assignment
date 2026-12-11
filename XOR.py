
ciphertext_hex = "4b595e5f6f695152455875444f4f4e59754b75414f5357"

ciphertext = bytes.fromhex(ciphertext_hex)


for key in range(256):

    decrypted = bytes(byte ^ key for byte in ciphertext)

    try:
        plaintext = decrypted.decode("utf-8")

      
        if all(char.isprintable() for char in plaintext):
            print(f"Key: {key} (0x{key:02x})")
            print(f"Plaintext: {plaintext}")
            print("-" * 40)

    except UnicodeDecodeError:
        continue
