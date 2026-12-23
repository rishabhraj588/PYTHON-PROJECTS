
from Crypto.Cipher import AES
from Crypto import Random
from binascii import b2a_hex
import sys


def main():

    # Check command-line arguments
    if len(sys.argv) < 2:
        print("Usage: python aes.py <plaintext>")
        sys.exit(1)

    # Get plaintext
    plain_text = sys.argv[1]

    # AES-128 key (16 bytes)
    key = b'this is a 16 key'

    # Generate random IV (16 bytes)
    iv = Random.new().read(AES.block_size)

    # Initialize AES encryption
    mycipher = AES.new(key, AES.MODE_CFB, iv=iv)

    # Encrypt plaintext
    encrypted_data = mycipher.encrypt(plain_text.encode())

    # Combine IV and ciphertext
    ciphertext = iv + encrypted_data

    # Initialize AES decryption
    mydecrypt = AES.new(key, AES.MODE_CFB, iv=iv)

    # Decrypt ciphertext
    decrypttext = mydecrypt.decrypt(encrypted_data)

    # Save IV + encrypted data to file
    with open("encrypted.bin", "wb") as file_out:
        file_out.write(ciphertext)

    # Display results
    print("The key k is:", key)
    print("IV is:", b2a_hex(iv).decode())
    print("The encrypted data is:", b2a_hex(encrypted_data).decode())
    print("The decrypted data is:", decrypttext.decode("utf-8"))


if __name__ == "__main__":
    main()
