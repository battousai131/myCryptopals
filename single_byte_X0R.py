def single_byte_xor(string:bytes):
    print(string)






if __name__ == "__main__":

    string = '1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736'
    print(type(string))
    # convert the string to a byte object
    string = bytes.fromhex(string)
    print(type(string))
