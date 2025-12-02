condition = 50 
count = 0

with open("input.txt") as f:
    for i in f:
        i = i.strip()
        if not i:
            continue 
        direction = i[0]
        value = int(i[1:])

        if direction == "L":
            step = -1
        
        else:
            step = 1
        
        for _ in range(value):
            condition = (condition +step)%100

            if condition == 0:
                count += 1

print(count)