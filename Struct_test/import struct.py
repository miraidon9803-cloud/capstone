import struct
import random

string = str(round(random.random(),2))

s = struct.Struct('4s')

packed_data = s.pack(string.encode('utf-8'))
print('utf8len', len(string.encode('utf-8')), 'packedlen', len(packed_data))

print(packed_data)

unpacked_data = struct.unpack('4s', packed_data)[0].decode('utf-8')
print(unpacked_data)