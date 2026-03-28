from datetime import datetime

class Course:
    def __init__(self, name, teacher, hours, credits, semester):
        self.name = name
        self.teacher = teacher
        self.hours = hours
        self.credits = credits
        self.semester = semester

    def show(self):
        print(f"{self.name} is taught by {self.teacher},{self.credits} credits, {self.hours} hours, semester: {self.semester}")

    def add_course(self, name, teacher, hours, credits, semester):
        return Course(name, teacher, hours, credits, semester)


# Classe pour suivre progression
class Update(Course):
    def __init__(self, name, teacher, hours, credits, semester, studied_hours):
        super().__init__(name, teacher, hours, credits, semester)
        self.studied_hours = studied_hours

    # calcul des heures restantes
    def remaining_hours(self):
        return self.hours - self.studied_hours

    def show(self):
        print(f"\n{self.name} (ONGOING)")
        print(f"Teacher: {self.teacher}")
        print(f"Studied: {self.studied_hours}h / {self.hours}h")
        print(f"Remaining: {self.remaining_hours()}h")


# Classe pour cours terminé
class Finished(Course):
    def __init__(self, name, teacher, hours, credits, semester, first_date, final_date, comment):
        super().__init__(name, teacher, hours, credits, semester)

        self.first_date = datetime.strptime(first_date, "%d %b %Y")
        self.final_date = datetime.strptime(final_date, "%d %b %Y")

        self.comment = comment

    # durée du cours
    def duration(self):
        return (self.final_date - self.first_date).days

    def show(self):
        print(f"{self.name} (FINISHED)")
        print(f"Teacher: {self.teacher}")
        print(f"Hours: {self.hours}")
        print(f"Start: {self.first_date.strftime('%d/%m/%Y')}")
        print(f"End: {self.final_date.strftime('%d/%m/%Y')}")
        print(f"Duration: {self.duration()} days")
        print(f"Comment: {self.comment}")


cours1 = Course("Mathematics", "Kim Anicet", 90, 6, "February 2026")
cours2 = cours1.add_course("Physics", "Patient Akili", 60, 4, "August 2026")
update1 = Update("Optic Fiber", "Anicet", 100, 5, "August 2026", 40)
finished1 = Finished("Base of Network","Nshokano",90,20,"February","01 Mar 2026","22 Sep 2026","Excellent")

courses = [cours1, cours2, update1, finished1]

for course in courses:
    course.show()

#never trust user input
#type d'erreur
#code de reponses