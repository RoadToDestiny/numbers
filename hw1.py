k = int(input())

num_length = 1
num_count = 9
start_num = 1

while k > num_length * num_count:
    k -= num_length * num_count
    num_length += 1
    num_count *= 10
    start_num *= 10

number = start_num + (k - 1) // num_length
digit_index = (k - 1) % num_length

print(str(number)[digit_index])
