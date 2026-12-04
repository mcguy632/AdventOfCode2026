with open("04-input.txt") as f:
    data = f.read()
    data2 = data.replace('\n','')
    data = data.splitlines()

#shortest string present will not work
#break into substrings
#first check if every char is the same ignoring ?
#if not check evens and odds
#if not check every third etc
def findMinCycle(barcode):
    for cycle_len in range(1, len(barcode)+1):
            substring_char = {}
            valid = True
            for idx in range(len(barcode)):
                if barcode[idx] == '?':
                    continue
                i = idx % cycle_len
                if i not in substring_char:
                    substring_char[i] = barcode[idx]
                elif substring_char[i] != barcode[idx]:
                    valid = False
                    break
            if valid:
                return cycle_len


sum = 0
for barcode in data:
    sum += findMinCycle(barcode)
print(f"Part 1 soln: {sum}, Part 2 soln: {findMinCycle(data2)}")
        