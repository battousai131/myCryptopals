from _3singleByteXOR import single_byte_xor_2
import base64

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

    print(f'{bin1} and asci code {a_num}')
    print(bin2)
    # print(bin1)
    # print(bin2)
    # we xor the string so that all the bits that differ
    # flip to 1 , than we count
    xor_string = bin(a_num^b_num)[2:]
    count = xor_string.count('1')
    return count 
 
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
    print(test)

    ## Some more testing for bit operation
    # a = b'h' #10 in decimal
    # b = b'o' # 12 in decimal
    # result = []
    # for letter1, letter2 in zip(string1,string2):
    #      result.append(bit_operations(letter1,letter2))
    #
    # print(sum(result))

