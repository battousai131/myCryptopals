import base64

def hex2b64(byte_string:bytes)-> str:
    return base64.b64encode(bytes.fromhex(byte_string)).decode()



if __name__ == "__main__":
    
    string = '49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d'
    byte_string = bytes.fromhex(string)
    result = hex2b64(byte_string)
    print(result)
