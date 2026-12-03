with open("03-input.txt") as f:
    data = f.read()

data = data.split('\n') #data[x][y] = column x row y

square_count = 0
num_rows = len(data)
for row in range(len(data)):
    for char in range(len(data[row])):
        if data[row][char] == '#':
            #look forward in the row
            for char2 in range(1,len(data[row][char:])): #char2 = horizontal distance from char to whatever character we're checking
                if row+char2 > num_rows-1: #account for 0 indexing
                    break #cant fit a square in space left to check so no point in checking anything else
                top_r = (data[row][char+char2] == '#')
                bot_l = (data[row+char2][char] == '#')
                bot_r = (data[row+char2][char+char2] == '#')

                if top_r & bot_l & bot_r:
                    square_count+=1

print(square_count)
