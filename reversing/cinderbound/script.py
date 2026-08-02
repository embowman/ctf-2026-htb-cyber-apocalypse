def target_function(char_code, state, i):
    calculated_val = (char_code ^ state) ^ ((i * 13) & 255)
    return calculated_val

target_list = (57, 129, 154, 31, 199, 192, 73, 243, 43, 176, 255, 173, 54, 203, 67, 15)
state = 90
result = ""

for i in range(len(target_list)):
    for char_code in range(256):
        if target_function(char_code, state, i) == target_list[i]:
            state = (state + char_code) & 255
            result += chr(char_code)
            break

print(result)
