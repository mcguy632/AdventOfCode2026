with open("03-input.txt") as f:
    data = f.read()

data = data.splitlines() #data[x][y] = column x row y

square_count = 0
num_rows = len(data)
num_cols = len(data[0])
for row in range(num_rows):
    for char in range(num_cols):
        if data[row][char] == '#':
            #corner found
            #check triangle formed by the diagonal from the character
            for vertical_d in range(num_rows - row):
                for horizontal_d in range(1,num_cols):
                    r2, c2 = row + vertical_d, char + horizontal_d
                    r3, c3 = row + horizontal_d, char - vertical_d
                    r4, c4 = r2 + horizontal_d, c2 - vertical_d

                    if c2 >= num_cols or r4 >= num_rows or c3 < 0:
                        break

                    if data[r2][c2] == '#' and data[r3][c3] == '#' and data[r4][c4] == '#':
                        square_count += 1

print(square_count)
