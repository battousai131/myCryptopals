from helpers import load_input
from base64 import b64decode
from Crypto.Cipher import AES

def aes_ecb_dec(key: bytes, ciphertext: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.decrypt(ciphertext)

if __name__=="__main__":
    # load the file encrypt the file
    ciphertext = load_input('7.txt')

    # AES
    plaintext = aes_ecb_dec(b'YELLOW SUBMARINE' , ciphertext)

    print(f"{plaintext=}")



