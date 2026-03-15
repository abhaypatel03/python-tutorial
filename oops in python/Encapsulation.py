class Bank :
    def __init__(self,balance):
        self.balance=balance
    def deposite(self,amount):
        self.balance+=amount
        print("new balnceis:",self.balance)

user=Bank(10000000)
user.deposite(500000)



class school:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print("name is ",self.name )
        print("age is ",self.age )  

student= school("rahul",40)
student.show()  
         


