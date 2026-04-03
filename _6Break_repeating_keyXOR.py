from _3singleByteXOR import single_byte_xor_2
import base64
from itertools import cycle, combinations

# file read function that gives us 
# byte string from the b64 encoded text
def load_input(path):
    with open(path, "r") as f:
        return base64.b64decode(f.read())


# 'The hamming distance is just the number of differing bit'
#   01010000
#   11111111
#   Divide and conquer
#   0101
#   1111
#   D and c
#   01
#   11
#   D and C 
#   0           ---> 
#   1           --->  single_byte_xor_2




def cal_hamming_distance(string1:bytes, string2:bytes)-> int:
    if len(string1)!= len(string2):
        raise ValueError("Strings must be of equal length")
    
    # maybe we have to add a check for even 
    return sum([bit_operations(letter1, letter2) for letter1,letter2 in zip (string1,string2)])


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


def guess_key_size(cipher:bytes, keysize:int)-> float:

    # we need to get the key size the  
    # challenge fixes it between 2 to 40
    # we use as length of the cipher text to caluclate hamming distance 4*times the keysize (4 keys are enough)
    # split cipher into chunks
    # print(cipher)
    chunks = [cipher[i:i+keysize] for i in range(0,keysize*4,keysize)]
    
    # this is probably causing the problem since we do not calculate every possibility but only between to adjascent bit_operations
    # caculate hamming distance between chunks
    # ham_dist = [cal_hamming_distance(chunks[i],chunks[i+1]) for i in range(len(chunks)-1)]
    # print(ham_dist)
    ham_dist = [cal_hamming_distance(chunk_a,chunk_b) for chunk_a,chunk_b in combinations(chunks,2)]
    # print(ham_dist)
    # we normalize it by the key size
    norm_ham = [distance/keysize for distance in ham_dist ]
    
    # we average them for our 8 blocks
    aver_ham = sum(norm_ham)/len(norm_ham)
    return aver_ham


def break_repeating(cipher:bytes) -> dict:
    
    # for key in range(2,40):
    #     print(key)
    #     print(guess_key_size(cipher,key))
    best_guess= [guess_key_size(cipher,key) for key in range(2,40)]
    print(best_guess)
    best_guess=min(best_guess)
    print(best_guess)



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
    print(f'The hamming distance of the test strings is:{test}')
    # The challenge is setting the keysize from 2 to 40
    




    plain = break_repeating(cipher_text)
    print(plain)


