# class student:
#     def __init__(self,name,list0fmarks):
#         self.name=name
#         self.list0fmarks=list0fmarks
#     def average(self):
#         sum=0
#         for i in self.list0fmarks: 
#             sum=sum+i
#         average=sum/2
#         print("averge is:",average)  
# student1=student("abhay",[64,89,98,78])
# student1.average()
class NumberCheck:

    @staticmethod
    def is_even(num):
        if num % 2 == 0:
            print("Number is Even")
        else:
            print("Number is Odd")


NumberCheck.is_even(11)





# class Student:
#     def __init__(self, name, listofmarks):
#         # self.name = name
#         self.listofmarks = listofmarks

#     def average(self):
#         total = 0
#         for i in self.listofmarks:
#             total = total + i

#         average = total / len(self.listofmarks)
#         print("average is:", average)


# student1 = Student("abhay", [100, 90, 80])
# student1.average()