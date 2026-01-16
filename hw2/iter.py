import itertools

# 生成所有长度为9的01串
i = 0
for combination in itertools.product('01', repeat=9):
    print(''.join(combination)+'+',end='')
    i += 1
    if(i % 8 ==0):
        print()