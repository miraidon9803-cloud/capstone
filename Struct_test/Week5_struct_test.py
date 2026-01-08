import struct

with open('C:\\Users\\User\\File\\Capstone\\Struct_c\\Struct_C\\Struct_C\\output', 'rb') as f:
    chunk = f.read(16)
    result = struct.unpack('dicccc', chunk)
    print(result)