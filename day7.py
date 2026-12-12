with open("day7.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()


rules = {}

for line in lines:
    if not line.strip():
        continue
    name, rule = line.split(" is ", 1)
    rules[name.strip()] = rule.strip()



# print(rules)


def get_coords(loc):
    rule = rules[loc]
    print(rule)
    if rule.startswith("at "):
        x,y = rule.split(",")
        x = x[3:]
        return int(x), int(y)
    elif "from " in rule:
        # print(rule.split( " from "))
        coords, source = rule.split(" from ")
        dx, dy = coords.split(",")
        sx, sy = get_coords(source.strip())

        return (sx + int(dx), sy + int(dy))
        
    elif rule.startswith("between "):
        start, end = rule.split("between ")
        end = end.split(" and ")
        print(end[0])
        x1, y1 = get_coords(end[0])
        
        x2, y2 = get_coords(end[1])
        return ((x1+x2) // 2), ((y1+y2) //2)


print(get_coords("X"))
