class counterClass():
    def __init__(self):
        self.first = [0,0]
        self.second = [0,0]
        self.third = [0,0]

        self.last = [0,float('inf')]
        self.last_but_one = [0,float('inf')]
        self.last_but_two = [0,float('inf')]

    def compare(self, key:int, count:int):
        if count > self.first[1]:
            self.third = self.second
            self.second = self.first
            self.first = [key, count]
        elif count > self.second[1]:
            self.third = self.second 
            self.second = [key, count]
        elif count > self.third[1]:
            self.third = [key, count]

        if count < self.last[1]:
            self.last_but_two = self.last_but_one
            self.last_but_one = self.last 
            self.last = [key,count]
        elif count < self.last_but_one[1]:
            self.last_but_two = self.last_but_one
            self.last_but_one = [key,count]
        elif count < self.last_but_two[1]:
            self.last_but_two = [key,count]
            
        return


    def answerOne(self):
        return self.first[0]*self.second[0]*self.third[0]

    def answerTwo(self):
        return self.last[0]*self.last_but_one[0]*self.last_but_two[0]

with open("01-input.txt") as f:
    data = f.read()
    data=data.split()
    counts = {}
    for num in data:
        if num not in counts:
            counts[num] = 1
        else:
            counts[num] += 1

counter = counterClass()
for num in counts:
    counter.compare(int(num), counts[num])

print(counter.answerOne(), counter.answerTwo())