
key = int(input("Enter XOR key: "))


if key < 0 or key > 255:
    print("Error: Key must be between 0 and 255.")
    exit()


ciphertext_hex = input("Enter ciphertext (HEX): ")

try:
   
    ciphertext = bytes.fromhex(ciphertext_hex)

   
    decrypted = bytes(byte ^ key for byte in ciphertext)

    
    print("Decrypted message:", decrypted.decode("utf-8"))

except ValueError:
    print("Error: Invalid hexadecimal ciphertext.")

except UnicodeDecodeError:
    print("Error: Decrypted data is not valid UTF-8.")
