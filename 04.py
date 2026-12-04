with open("04-input.txt") as f:
    data = f.read()
    data = data.splitlines()

#shortest string present will not work
#break into substrings
#first check if every char is the same ignoring ?
#if not check evens and odds
#if not check every third etc

sum = 0
for barcode in data:
    for cycle_len in range(1, len(barcode)+1):
        substring_char = {}
        valid = True
        #print(f"CHECKING CYCLE LEN {cycle_len}")
        for idx in range(len(barcode)):
            if barcode[idx] == '?':
                continue
            i = idx % cycle_len
            if i not in substring_char:
                #print(f"bucket {i} set to {barcode[idx]}")
                substring_char[i] = barcode[idx]
            elif substring_char[i] != barcode[idx]:
                #print(f"letter {barcode[idx]} does not fit in bucket {i} ({substring_char[i]})")
                valid = False
                break
        if valid:
            sum += cycle_len
            #print(f"min cycle length for string {barcode}: {cycle_len}")
            break
print(sum)
        