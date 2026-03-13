from _3singleByteXOR import single_byte_xor_2


def load_input(path):
    with open(path, "r") as f:
        return [line.strip() for line in f]




if __name__ == "__main__":
    # We start by loading our file with the hex_strings
    hex_strings = load_input("4.txt")
    # we now have a list of hexstrings (no bytes yet)
    # We transform it to bytes
    byte_strings = [bytes.fromhex(hex_string) for hex_string in hex_strings]
    res = []
    # de = {}
    xor_arr_dict = [single_byte_xor_2(byte_string)for byte_string in byte_strings]
    high_score=0
    # for item in xor_arr_dict:
    #     if item['Score'] > high_score:
    #         high_score=item['Score']
    #         de = item
    #we can not do this in the other function since we don't save the 
    # bad results in one dict
    de = max(xor_arr_dict,key=lambda  item: item['Score'])
    print(de)
