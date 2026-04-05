from _2fixedXOR import fixedXOR_2_short
from _1hex2b64 import hex2b64
import base64

# def fixedXOR_2_short(cipher:bytes, key:bytes) -> bytes:
#     return bytes([c^k for c,k in zip(cipher,key)])
def load_input(path):
    with open(path, "r") as f:
        return base64.b64decode(f.read())


def repeating_xor(text:bytes, key:bytes) -> bytes:
    #1) check length of text and key
     
    #2 we slice it in pieces as big as our key
    # implement type checks 
    chunks = [text[i:i+len(key)] for i in range(0,len(text),len(key))]
    # # We get the result as bytes object (in hex)
    return bytes(''.join([fixedXOR_2_short(chunk,key).hex() for chunk in chunks]),'ascii')
    




if __name__ == "__main__":
    bytes_text = b'''Burning 'em, if you ain't quick and nimble\nI go crazy when I hear a cymbal'''
    expected_blob = '''0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272
a282b2f20430a652e2c652a3124333a653e2b2027630c692b20283165286326302e27282f'''
    # we need to remove the newlines
    expected_blob = expected_blob.replace('\n',"") 
    # key = b'ICE'
    bytes_text = load_input('6.txt')
    key = b'Terminator X: Bring the noise'
    # result_bytes = bytes.fromhex(result_blob.replace('\n', '').replace(' ', '')) 
    test = repeating_xor(bytes_text,key)
    test = bytes.fromhex(test.decode())
    print(test)
    # print(hex2b64(test))
    if test == expected_blob:
        print(f'Successfully encrypted !')
