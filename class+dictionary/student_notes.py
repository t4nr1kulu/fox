
class Student:
    def __init__(self,student_id,name):
        self.grades = []
        self.name=name
        self.student_id=student_id
    def add_grades(self,grade):
        if grade >=0 and grade <= 100 :
            self.grades.append(grade)
            return True
        else:
            return False
    def aver(self):
        if len(self.grades) == 0:
            return 0
        else:
            grades = sum(self.grades)/len(self.grades)
            return grades
    def __str__(self):
        return f"{self.student_id} - {self.name} | Ort: {self.aver()}"


students={
    "S01" : Student("S01","TAHA"),
    "S02" : Student("S02","İsmail")
}
students["S01"].add_grades(74)
students["S02"].add_grades(774)

for s in students.values():
    print(s)