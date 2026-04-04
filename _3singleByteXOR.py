from _2fixedXOR import fixedXOR_2_short
import base64



weights = {
    'e':12,'t':9,'a':8,'o':7,'i':7,'n':7,
    's':6,'r':6,'h':5,'l':4
}

# weights_int = {
#     101: 12, 116: 9, 97: 8, 111: 7, 105: 7, 110: 7,
#     115: 6, 114: 6, 104: 5, 108: 4
# }
weights = {
    ' ': 15,  
    'e': 12, 't': 9, 'a': 8, 'o': 7, 'i': 7, 'n': 7,
    's': 6,  'r': 6, 'h': 5, 'l': 4, 'd': 4, 'c': 3,
    'u': 3,  'm': 3, 'f': 2, 'p': 2, 'g': 2, 'w': 2,
    'y': 2,  'b': 1, 'v': 1, 'k': 1, 'x': 1, 'j': 1,
    'q': 1,  'z': 1
}

def single_byte_xor(string:bytes)-> dict:
    
    best_guess = {}
    #1 we first need a key to xor against
    # we can simple loop over 1 to 256 to get 
    # every key possible
    # 2 since for python xor (^) we need 
    # integers can keep it as integer
    top_score = 0
    key_length = len(string)
    for key in range(256):
        
        decipher = {"decipher_str": "","key":"", "score": 0}
        # print(key)
        decipher["key"] = bytes.fromhex(str(key_length * bytes(key)))
        print(decipher["key"]) 
        # now that we have our key
        # we need to set it to the same lenght as our 
        # cipher string
        # We already transformed the hex to a binary
        # so we can simply check the length
     
        # we have to get it back to a string
        # to get the correct length
        # but than we need it as hex for
        # our function
        
        # now call our fixed xor function
        hex_string = fixedXOR_s(string, decipher["key"])
        # we now have a hex string 
        # that we only have to convert to normal text
        try:
            decipher["decipher_str"] = bytes.fromhex(hex_string).decode('ascii')
        except Exception as e:
            continue
        try:
            decipher["score"] = score_text(decipher["decipher_str"], weights)
            # top_score=decipher["score"] if decipher["score"] > top_score else top_score 
            # We save the best Guess
            if decipher["score"] > top_score:
                top_score=decipher["score"]
                best_guess = decipher
         
        except Exception as e:
            continue
    return best_guess
        # if decipher["score"] > 10:
        # print(decipher)
#https://norvig.com/mayzner.html

def single_byte_xor_2(cipher:bytes)-> dict:
    high_score = 0
    best_guess = {}
    key_length = len(cipher)
    for i in range(256):
        # print(bytes([i]))
        key = key_length * bytes([i])
        # print(key)
        decipher_bytes = fixedXOR_2_short(cipher, key)
        # print(decipher_bytes)
        score = score_text_byte(decipher_bytes, weights)


        if score > high_score:
            high_score = score
            best_guess['decipher_bytes'] = decipher_bytes
            best_guess['Score'] = high_score
            best_guess['key'] = key
    return best_guess 



# def count_freq_letters(string: str) -> dict:
#     letter_count = {}
#     letter_count['e'] = string.count('e') + string.count('E')
#     letter_count['t']= string.count('t') + string.count('T')
#     letter_count['a']= string.count('a') + string.count('A')
#     letter_count['o']= string.count('o') + string.count('O')
#     letter_count['i']= string.count('i') + string.count('I')
#
#     letter_count['n']= string.count('n') + string.count('N')
#
#     letter_count['s']= string.count('s') + string.count('S')
#     letter_count['r']= string.count('r') + string.count('R')
#
#     letter_count['h']= string.count('h') + string.count('H')
#     letter_count['l']= string.count('l') + string.count('L')
#     print(letter_count)
#     print(sum(letter_count.values()))
#     return letter_count

# def count_freq_letters(string: str) -> dict:
#     weights = {'e': 12, 't': 9, 'a': 8, 'o': 7, 'i': 7, 'n': 7, 's': 6, 'r': 6, 'h': 5, 'l': 4}
#     counts = Counter(string)
#     score = sum(counts.get(letter, 0) * weight for letter, weight in weights.items())
#     return score
def score_text(string:str, weights:dict) -> int:
    score = 0
    for c in string:
        score += weights.get(c,0)
    return score
def score_text_byte(decipher:bytes, weights:dict) -> int:
    return sum(weights.get(chr(b).lower(), 0) for b in decipher)


if __name__ == "__main__":
    string = '1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736'
# def fixedXOR_s(cipher:bytes, key: bytes) -> str:
    # convert he string to a byte object
    string = bytes.fromhex(string)
    result = single_byte_xor_2(string)
    print(result)
