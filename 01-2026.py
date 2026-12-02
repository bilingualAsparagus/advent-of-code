x = {}
with open("input.txt") as f:
    for line in f:
        line = int(line[:-1])
        if line not in x:
            x[line] = 1
        else:
            x[line] = x.get(line)+1
x_order = list(sorted(x.items(), key=lambda item: item[1], reverse=True))

print(x_order)

print(x_order[0][0] * x_order[1][0] * x_order[2][0])

print(x_order[-1][0] * x_order[-2][0] * x_order[-3][0])
