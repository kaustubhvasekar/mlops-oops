class Employee:
    def __init__(self,name,id,salary):
        self.name = name
        self.salary = salary
        self.id = id

    def display_info(self):
        print(self.name," ",self.id," ",self.salary)

sam = Employee("sam",1,50000)
sam.display_info()
