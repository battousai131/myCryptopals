from _2fixedXOR import fixedXOR_2_short


# def fixedXOR_2_short(cipher:bytes, key:bytes) -> bytes:
#     return bytes([c^k for c,k in zip(cipher,key)])


def repeating_xor(text:bytes, key:bytes) -> bytes:
    #1) check length of text and key
     
    #2 we slice it in pieces as big as our key

    chunks = [text[i:i+3] for i in range(0,len(text),3)]
    result = ''.join([fixedXOR_2_short(chunk,key).hex() for chunk in chunks])
    return result




if __name__ == "__main__":
    bytes_text = b'''Burning 'em, if you ain't quick and nimble\nI go crazy when I hear a cymbal'''
    expected_blob = '''0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272
a282b2f20430a652e2c652a3124333a653e2b2027630c692b20283165286326302e27282f'''
    # we need to remove the newlines
    expected_blob = expected_blob.replace('\n',"") 
    key = b'ICE'
    # result_bytes = bytes.fromhex(result_blob.replace('\n', '').replace(' ', '')) 
    test = repeating_xor(bytes_text,key)

    if test == expected_blob:
        print(f'Successfully encrypted !')
