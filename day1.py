list = input().splitlines()

counts = {}

for item in list:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1
    
print(counts)

top = 1000000
twotop = 1000000
threetop = 10000000

answer = []

thing = 0

for item in counts:
    if counts[item] <= top:
        top = counts[item]
        thing = item
    
counts.pop(thing)
answer.append(thing)

for item in counts:
    if counts[item] <= twotop:
        twotop = counts[item]
        thing = item
    
counts.pop(thing)
answer.append(thing)

for item in counts:
    if counts[item] <= threetop:
        threetop = counts[item]
        thing = item
    
counts.pop(thing)
answer.append(thing)

print(int(answer[0])*int(answer[1])*int(answer[2]))
