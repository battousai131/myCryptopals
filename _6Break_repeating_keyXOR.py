from _3singleByteXOR import single_byte_xor_2
from _5implement_repeating_key_XOR import repeating_xor
import base64
from itertools import cycle, combinations

# file read function that gives us 
# byte string from the b64 encoded text
def load_input(path):
    with open(path, "r") as f:
        return base64.b64decode(f.read())



def cal_hamming_distance(string1:bytes, string2:bytes)-> int:
    if len(string1)!= len(string2):
        raise ValueError("Strings must be of equal length")
    
    # maybe we have to add a check for even 
    return sum([bit_operations(letter1, letter2) for letter1,letter2 in zip (string1,string2)])

# counts the number of 1 bits
def bit_operations(a_num,b_num):

    # we do it manually first
    # t and w
    bin1 = bin(a_num)[2:].zfill(8)
    bin2 = bin(b_num)[2:].zfill(8)

    # we xor the string so that all the bits that differ
    # flip to 1 , than we count
    xor_string = bin(a_num^b_num)[2:]
    count = xor_string.count('1')
    return count 


# guesses the size of the key
def guess_key_size(cipher:bytes, keysize:int) -> dict:
    
    chunks = [cipher[i:i+keysize] for i in range(0,keysize*4,keysize)]
    
    ham_dist = [cal_hamming_distance(chunk_a,chunk_b) for chunk_a,chunk_b in combinations(chunks,2)]

    norm_ham = [distance/keysize for distance in ham_dist ]

    aver_ham = sum(norm_ham)/len(norm_ham)
    keyobject = {'keysize':keysize, 'keyscore':aver_ham}
    return keyobject

def transpose_cipher(cipher:bytes, keysize:int) -> list:
    cipher_chunks = [cipher[i:i+keysize] for i in range(0, len(cipher),keysize)]
    # print(len(cipher_chunks[0]))
    # print(f'this are your chunks: {cipher_chunks}\n')
    # we need a list of lists
    cipher_list = [list(chunk) for chunk in cipher_chunks]

    # we check for padding and add it if needed
    for block in reversed(cipher_list):
        # print(list(block))
        if len(block) < keysize:
            print(f'there is block with the wrong length')
            print(f'we add 0 as padding')
            block += [0] * (keysize -len(block))
            cipher_list[-1] = block
    

    # print(f'the length of the cipher list of lists is :{len(cipher_list)}\n \n')
    # print(f'This is the cipher list in a list: \n {cipher_list}\n \n')
    # the * is key to unpack the list of lists
    transposed = [bytes(x) for x in zip (*cipher_list)]
     
    return transposed




# the function does not yet return the corret
# dict but only a bytes hex string
def break_repeating(cipher:bytes) -> dict:
    
    
    # calculate the most probable keysize
    key_size_guess= [guess_key_size(cipher,key) for key in range(2,40)]
    # get the key with the lowest score
    best_guess = min(key_size_guess, key=lambda x: x['keyscore'])
    print(best_guess)
    # Transpose the cipher text
    transposed = transpose_cipher(cipher, best_guess['keysize'])
    # we finally try to guess the actual key 
    # for every piece of the cipher we can now calculate a simple 
    # single byte xor
    

    #
    # for key_seg in transposed:
    #     temp = chr(single_byte_xor_2(key_seg)['key'][0])
    #     print(temp)
    #     key = temp['key']
    #     key = chr(key[0])
    #     key += key
    #     print(key)
    #
      
    key = bytes([(single_byte_xor_2(key_seg)['key'][0]) for key_seg in transposed])
    print(key)

    # We now have our key and can simply decrypt it with our repeating key XOR function from challenge 05
    return repeating_xor(cipher, key)


if __name__ == "__main__":
    # We read the file and decode the b64 to 
    # bytes
    cipher_text = load_input('6.txt')
    # print(cipher_text)
    # We have to first write a function to calculate 
    # the hamming distance between two byte strings
    # 'The hamming distance is just the number of differing bit'
    string1 = b'this is a test'
    string2 = b'wokka wokka!!!'
    test = cal_hamming_distance(string1,string2)
    # print(f'The hamming distance of the test strings is:{test}')
    # The challenge is setting the keysize from 2 to 40
    




    plain = break_repeating(cipher_text)
    # as hex 
    # print(plain)
    # as text bytes
    # print(bytes.fromhex(plain.decode()))
    # as text string
    
    print(bytes.fromhex(plain.decode()).decode())

