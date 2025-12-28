#passing variable length arguments
def var_len_func(*data):
    sum = 0
    for i in data:
        sum = sum + i
    return sum

#main
res = var_len_func(1,2,3)
print(res)

res = var_len_func(1,2,3,4,5)
print(res)
