import math


inputs = ["*8", "oct", "0->9", "*7", "/2", "1->9", "bksp", "3", "2"]


foundNums = set()

for input in inputs:
    num = 0
    if input == "*8":
        num *= 8
        if len(str(num)) <= 4:
            foundNums.add(num)
    elif input == "oct":
        num = oct(num)
        num = num[2:]
        if len(str(int(num))) <= 4:
            foundNums.add(int(num))
    elif input == "0->9":
        strings = str(num)
        for letter in strings:
            if letter == "0":
                strings = strings.replace(letter, "9")
        num = int(strings)
        if len(str(num)) <=  4:
            foundNums.add(num)
    elif input == "*7":
        num *= 7
        if len(str(num)) <= 4:
            foundNums.add(num)
    elif input == "/2":
        num /= 2
        num = math.floor(num)
        if len(str(num)) <= 4:
            foundNums.add(num)
    elif input == "1->9":
        strings = str(num)
        for letter in strings:
            if letter == "1":
                strings = strings.replace(letter, "9")
        num = int(strings)
        if len(str(num)) <= 4:
            foundNums.add(num)
    elif input == "bksp":
        foundNums.add(0)
    elif input == "3":
        num = 3
        foundNums.add(num)
    elif input == "2":
        num = 2
        foundNums.add(num)

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(num)) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))


foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))

foundNumstemp = foundNums.copy()

for nums in foundNumstemp:
    for input in inputs:
        num = nums
        if input == "*8":
            num *= 8
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "oct":
            num = oct(num)
            num = num[2:]
            if len(str(int(num))) <= 4:
                foundNums.add(int(num))
        elif input == "0->9":
            strings = str(num)
            for letter in strings:
                if letter == "0":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "*7":
            num *= 7
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "/2":
            num /= 2
            num = math.floor(num)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "1->9":
            strings = str(num)
            for letter in strings:
                if letter == "1":
                    strings = strings.replace(letter, "9")
            num = int(strings)
            if len(str(num)) <= 4:
                foundNums.add(num)
        elif input == "bksp":
            strings = str(num)
            strings = strings[:-1]
            if strings == "":
                strings = "0"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "3":
            strings = str(num)
            strings += "3"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))
        elif input == "2":
            strings = str(num)
            strings += "2"
            if len(str(int(strings))) <= 4:
                foundNums.add(int(strings))


foundNumstemp = foundNums.copy()

for num in foundNumstemp:
    if len(str(num)) > 4:
        foundNums.remove(num)



sum = 0
for num in foundNums:
    sum += num


# print(foundNums)
print(sum)