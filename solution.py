condition = 50 
count = 0

with open("input.txt") as f:
    for i in f:
        i = i.strip()
        direction = i[0]
        value = int(i[1:])

        if direction == "L":
            condition = (condition - value) %100

        else:
            condition = (condition + value) %100

        if condition == 0:
            count += 1 

print(count)