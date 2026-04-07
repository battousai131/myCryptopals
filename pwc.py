import base64
from _3singleByteXOR import single_byte_xor_2
import codecs
# this looks like base64 but with padding on the wrong side
string = '=QSb6hXflJGbqg3ftpCbkpSQNlUSVtFXbVlRTtESVJESGVVTf5lQI9VTVxlK/1GfgpiYzRieglmSrRmZ+9GajhnfkInZk9nK7tGZqI2ckoHYppUbo9ne8hmfkg3a8hWbrRmKmI2ckoHYpp0ZttGewh3c6RCewxXYkBnKmI2ckoHYpp0akhXftxXb4lGJrhGc8xmKzxHZwhnKrRmeqIGaGpyKstGa81GZzJWbk9mfrhmW'
# let's reverse it 
string = string[::-1]
# print(string)
# we decode base64
string = base64.b64decode(string)
# print(string)

# I honestly did this more 
string = single_byte_xor_2(string)
# print(string)
# at this ponit the string does look like actual text but it seems as 
# if the letters were shifted a certain amount to the left or right
#

result = codecs.decode(string['decipher_bytes'].decode(), 'rot_13')
print(result)
