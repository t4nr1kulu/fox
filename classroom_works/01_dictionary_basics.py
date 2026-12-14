class Student:
    def __init__(self,student_id,name):
        self.name = name
        self.student_id =student_id
    
sukru = Student("Sukru Taha Tanrıkulu","2405109030")
ayse = Student("Ayse Demir","11233242578")


print(sukru.name,sukru.student_id)
print(ayse.name,ayse.student_id)

sukru.name = "Sukru can tanrıkulu"
print(sukru.name)
print(type(sukru))