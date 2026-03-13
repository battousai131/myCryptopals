# Originally I returned a string , which causes a lot of problems later
# So we will returtn bytes

def fixedXOR(cipher:bytes, key:bytes)->str:
    result = []
    # We use zip to get two 'paralell' lists
    for c,k in zip(cipher, key):
        # we slice '0x' from the hex string right away
        res = hex(c ^ k)[2:]
        result.append(res)
    
    result =  ''.join(result)
    return bytes.fromhex(result)
def fixedXOR_short(string:str, key:str)->str:

    # 1 convert the strnig 
    chunks_string =  [string[i:i+2] for i in range(0, len(string),2) ]
    chunks_key =  [key[i:i+2] for i in range(0, len(key),2) ]
    return ''.join([(hex(int(pair,16)^int(chunks_key[i],16))[2:]) for i, pair in enumerate (chunks_string) ])

 
    
def fixedXOR_s(cipher:bytes, key: bytes) -> bytes:

    return bytes.fromhex(''.join([hex(c^k)[2:]for c,k in zip (cipher, key)]))

# okay another major problem is
# that I did a lot of unneccessary conversion
def fixedXOR_2(cipher:bytes, key:bytes) -> bytes:
    result = []
    for c,k in zip (cipher,key):
        res = c ^ k
        result.append(res)
    return

def fixedXOR_2_short(cipher:bytes, key:bytes) -> bytes:
    return bytes([c^k for c,k in zip(cipher,key)])

if __name__ == "__main__":
    cipher = '1c0111001f010100061a024b53535009181c'
    key = '686974207468652062756c6c277320657965'
    res = '746865206b696420646f6e277420706c6179'
    # We start by converting the strings to bytes

    byte_cipher = bytes.fromhex(cipher)
    byte_key = bytes.fromhex(key)

    result = fixedXOR_2_short(byte_cipher,byte_key)
    # result = fixedXOR_s(byte_cipher,byte_key)
    print(result)
