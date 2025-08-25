import os

os.system('cls' if os.name == 'nt' else 'clear')

class List(list):
    def prepend(self, item):
        self.insert(0, item)

list = List([3, 4, 5])

list.append(6)

list.prepend(0)

print(list)