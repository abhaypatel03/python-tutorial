class  student:
    schoolname="sps"
    def __init__(self,name,course):
        self.name=name
        self.course=course
student1= student("abhay","diploma")
print("student1 name-->",student1.name)
print("student1 course-->",student1.course)
student2= student("golu","bca")
print("student2 name-->",student2.name)
print("student2 course-->",student2.course)
    