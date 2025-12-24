class DynamicArray:
    def __init__(self, capacity=5):
        self.size = 0
        self.capacity = capacity
        self.array = [None] * capacity

    def add(self, data):
        
        if (self.size >= self.capacity):
            self.grow()
        
        self.array[self.size] = data
        self.size = self.size + 1

    def insert(self,index, data):
        if(self.size >= self.capacity):
            self.grow()
        
        for i in range(self.size, index, -1):
            self.array[i] = self.array[i - 1]
        
        self.array[index] = data
        self.size = self.size + 1

    def delete(self, data):
        for i in range(self.size):
            if(self.array[i] == data):
                for j in range(self.size-i-1):
                    self.array[i+j] = self.array[i+j+1]
                self.array[self.size - 1] = None
                self.size = self.size - 1
                if(self.size <= int(self.capacity/3)):
                    self.shrink()
                break

    def search(self, data):
        for i in range(self.size):
            if(self.array[i] == data):
                return i
        return -1
               
    def grow(self):
        new_arr = DynamicArray(self.capacity*2)

        for i in range(self.size):
            new_arr.array[i] = self.array[i]
        
        self.capacity = new_arr.capacity
        self.array = new_arr.array

    def shrink(self):
        new_arr = DynamicArray(int(self.capacity/2))

        for i in range(self.size):
            new_arr.array[i] = self.array[i]
        
        self.capacity = new_arr.capacity
        self.array = new_arr.array

    def isEmpty(self):
        return self.size == 0
    
    def toString(self):

        string = ""

        for i in range(self.size):
            string += self.array[i] + ", "
        
        if(string != ""):
            string = "[" + string[0: len(string) - 2] + "]"

        else:
            string = "[]"

        return string

arr = DynamicArray()
arr1 = DynamicArray(20)

print(arr.capacity)
# print(arr1.capacity)

arr.add("A")
arr.add("B")
arr.add("C")
arr.add("D")
arr.add("E")
arr.add("F")

# arr.insert(0, "X")

arr.delete("A")
arr.delete("B")
arr.delete("C")
# print(arr.search("C"))

print(arr.toString())
# print(f"Is Dynamoc array empty? = {arr.isEmpty()}")
print(f"Size = {arr.size}")
print(f"capacity = {arr.capacity}")