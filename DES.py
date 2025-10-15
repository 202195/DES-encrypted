plain_text = input("Input your plain text:")
key = input("Input your key value:")

first = [58,50,42,34,26,18,10,2,
         60,52,44,36,28,20,12,4,
         62,54,46,38,30,22,14,6,
         64,56,48,40,32,24,16,8,
         57,49,41,33,25,17,9,1,
         59,51,43,35,27,19,11,3,
         61,53,45,37,29,21,13,5,
         63,55,47,39,31,23,15,7]


second = [57,49,41,33,25,17,9,
           1,58,50,42,34,26,18,
           10,2,59,51,43,35,27,
           19,11,3,60,52,44,36,
           63,55,47,39,31,23,15,
           7,62,54,46,38,30,22,
           14,6,61,53,45,37,29,
           21,13,5,28,20,12,4
           ]


third = [14,17,11,24,1,5,
         3,28,15,6,21,10,
         23,19,12,4,26,8,
         16,7,27,20,13,2,
         41,52,31,37,47,55,
         30,40,51,45,33,48,
         44,49,39,56,34,53,
         46,42,50,36,29,32]

E = [32,1,2,3,4,5,
     4,5,6,7,8,9,
     8,9,10,11,12,13,
     12,13,14,15,16,17,
     16,17,18,19,20,21,
     20,21,22,23,24,25,
     24,25,26,27,28,29,
     28,29,30,31,32,1]

S_BOXES = [
    [  # S1
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
    ],
    [  # S2
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
    ],
    [  # S3
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
    ],
    [  # S4
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
    ],
    [  # S5
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
    ],
    [  # S6
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
    ],
    [  # S7
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
    ],
    [  # S8
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
    ],
]

P = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6
]

def shift_one(text:str)->str:
    if(len(text))==56:
        temp_1 = text[1:28]+text[0]
        temp_2 = text[29:]+text[28]
        text = temp_1+temp_2
        return text
    else:
        return "Something is wrong!!!"

def shift_two(text:str)->str:
    if(len(text)==56):
        temp_1 = text[2:28]+text[0:2]
        temp_2 = text[30:]+text[28:30]
        text = temp_1 + temp_2
        return text
    else:
        return "Something is wrong!!!"
    
def changing(a:str,b:list)->str:
    txt = ""
    for i in range(len(b)):
        txt = txt+str(a[b[i]-1])
    return txt

def after_shift(key_round:str,right:str)->str:
    expanded_right = changing(right, E)
    
    XOR = ""
    for i in range(len(expanded_right)):
        if key_round[i] == expanded_right[i]:
            XOR = XOR + '0'
        else:
            XOR = XOR + '1'

    S_output = ""
    for i in range(8):
        block = XOR[i*6:(i+1)*6]
        row = int(block[0] + block[5], 2)
        col = int(block[1:5], 2)
        
        s_value = S_BOXES[i][row][col]
        S_output += format(s_value, '04b')

    final = changing(S_output, P)
    
    if len(final) == 32:
        print("S box converting is successful")
    else:
        print("Something is wrong")
    
    return final

plain_hex = plain_text.encode().hex()
key_hex = key.encode().hex()

if len(plain_hex)<16: 
    plain_hex=(16-len(plain_hex))*"0"+plain_hex
if len(key_hex)<16:
    key_hex = (16-len(key_hex))*"0"+key_hex

plain_bytes = bytes.fromhex(plain_hex)
plain_binary = ''.join(format(b,'08b') for b in plain_bytes)

key_bytes = bytes.fromhex(key_hex)
key_binary = ''.join(format(b,'08b') for b in key_bytes)

plain_binary1 = ' '.join(plain_binary[i:i+4] for i in range(0,len(plain_binary),4))
key_binary1 = ' '.join(key_binary[i:i+4] for i in range(0,len(key_binary),4))

print(f"\nPlain text in HEX:\t{plain_hex}\nKey in HEX:\t{key_hex}")
print(f"\n\nPlain text in BINARY:\t{plain_binary1}\nKey in BINARY:\t{key_binary1}")

text_1 = changing(plain_binary, first)
print(f"\n\nFirst round text:\t{text_1}")

temp_hex = hex(int(text_1,2))[2:].zfill(16)
print(f"\n\nFirst round text in HEX:\t{temp_hex}")

Left = temp_hex[0:8]
Right = temp_hex[8:]
print(f"\n\nLeft value:{Left}\nRight value:{Right}")
left = format(int(Left,16),'032b')
right = format(int(Right,16),'032b')

key_x = changing(key_binary, second)
print(f"\nFirst round key:\t{key_x[0:28]} | {key_x[28:]}")

cur_key = key_x
cur_left = left
cur_right = right

for i in range(1,17):
    if i == 1 or i == 2 or i == 9 or i == 16:
        cur_key = shift_one(cur_key)
    else:
        cur_key = shift_two(cur_key)

    round_key = changing(cur_key, third)  # to 48-bit

    f_result = after_shift(round_key, cur_right)

    new_right = ""
    for j in range(len(cur_left)):
        if cur_left[j] == f_result[j]:
            new_right += '0'
        else:
            new_right += '1'
    
    cur_left = cur_right
    cur_right = new_right
    
    print(f"Round {i}: L={format(int(cur_left, 2), '08x')} R={format(int(cur_right, 2), '08x')}")

print(f"\nFinal L: {format(int(cur_left, 2), '08x')}")
print(f"Final R: {format(int(cur_right, 2), '08x')}")
print(f"Key after 16 round of shifting:\t{cur_key}")