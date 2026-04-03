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
    test = b'hey I am dodo'
    test2 = b'This is great'
    a = b'a'
    b = b'b'
    k = b'z'
    key= b'abrakadabra15'
    if len(test) == len(test2) and len(test) == len(key):
        print(f'Matching lengths {len(test)}')
    result = fixedXOR_2_short(byte_cipher,byte_key)
    
    c1 = fixedXOR_2_short(test,key)
    c2 = fixedXOR_2_short(test2,key)

    c1orc2 = fixedXOR_2_short(c1,c2)
    p1orp2 = fixedXOR_2_short(test,test2)
    bin_num1= ''.join([bin(letter)[2:] for letter in c1orc2])
    
    bin_num2= ''.join([bin(letter)[2:] for letter in p1orp2])

    print(f'Cipher a xor Cipher b :{c1orc2} and in binary {bin_num1} \n')
    print(f'Plain a xor plain b : {p1orp2} and in binary {bin_num2}\n')
    

    if c1orc2 == p1orp2:
        print(f'Matching output')
    C1 = fixedXOR_2_short(a,k)
    C2 = fixedXOR_2_short(b,k)
    print(f'Cipher 1:{C1} and in binary {bin(C1[0])[2:]} original byte: {a}')
    print(f'Cipher 2:{C2} and in binary {bin(C2[0])[2:]} orginal byte: {b}')
    
    # We calculate the xor of C1 and C2
    C1xorC2 = fixedXOR_2_short(C1,C2)
    print(f'C1 ^ C2 : {C1xorC2} and in binary {bin(C1xorC2[0])[2:]}')
    # we calculate the xor of a and b our plain text
    axorb = (fixedXOR_2_short(a,b))
    print(f'a^b : {axorb} and in binary {bin(axorb[0])[2:]}')



    # result = fixedXOR_s(byte_cipher,byte_key)
    # print(result)
