from datetime import datetime

class User:
    def __init__(self, username, password, name, email, university):
        self.username = username
        self._password = password  # encapsulé
        self.name = name
        self.email = email
        self.university = university
        self._status = "active"

    def check_password(self, password):
        return self._password == password

    def change_password(self, new_password):
        self._password = new_password

    def activate(self):
        self._status = "active"

    def suspend(self):
        self._status = "suspended"

    @property
    def status(self):
        return self._status


class SuperAdmin(User):
    def __init__(self, username, password, name, email, university, role, permission=None, lastlogin=None):
        super().__init__(username, password, name, email, university)
        self.__role = role
        self.permission = permission
        self.lastlogin = lastlogin or datetime.now()
        
    @property
    def role(self):
        return self.__role    

    def create_university(self, name, admin_username, admin_password, admin_name, admin_email):
        university = University(name)
        admin = UniversityAdmin(admin_username, admin_password, admin_name, admin_email, university, [])
        university.admin = admin
        return university, admin


class UniversityAdmin(User):
    def __init__(self, username, password, name, email, university, departments_managed):
        super().__init__(username, password, name, email, university)
        self.departments_managed = departments_managed 
    
    def add_department(self, department):
        self.departments_managed.append(department)

    def create_department(self, name):
        return Department(name)

    def create_head_of_department(self, username, password, name, email, university, delegate=None, performance_metrics=None):
        return HeadOfDepartment(username, password, name, email, university, delegate, performance_metrics)


class HeadOfDepartment(User):
    def __init__(self, username, password, name, email, university, delegate=None, performance_metrics=None):
        super().__init__(username, password, name, email, university)
        self.delegate = delegate
        self.performance_metrics = performance_metrics or {}

    def create_delegate(self, username, password, name, email, university, entries_created=0, workload_hours=0):
        return Delegate(username, password, name, email, university, entries_created, workload_hours)


class Delegate(User):
    def __init__(self, username, password, name, email, university, entries_created=0, workload_hours=0):
        super().__init__(username, password, name, email, university)
        self.entries_created = entries_created
        self.workload_hours = workload_hours

    def add_daily_entry(self, course, hours, topic, present_students):
        self.entries_created += 1
        self.workload_hours += hours
        return course.add_entry(hours, topic, present_students)


class University:
    def __init__(self, name):
        self.name = name
        self.departments = []
        self.admin = None

    def add_department(self, department):
        self.departments.append(department)


class Department:
    def __init__(self, name):
        self.name = name
        self.classes = []
        self.head = None

    def add_class(self, class_group):
        self.classes.append(class_group)


class ClassGroup:
    def __init__(self, name, total_students):
        self.name = name
        self.total_students = total_students
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)


class Course:
    def __init__(self, name, teacher, planned_hours, class_group):
        self.name = name
        self.teacher = teacher
        self.planned_hours = planned_hours
        self._completed_hours = 0
        self.class_group = class_group
        self.entries = []

    def add_entry(self, hours, topic, present_students):
        if hours <= 0:
            raise ValueError("Invalid hours value")

        if present_students > self.class_group.total_students:
            raise ValueError("Present students exceed total students")

        entry = DailyEntry(hours, topic, present_students, self.class_group.total_students)
        self.entries.append(entry)
        self._completed_hours += hours

    @property
    def completed_hours(self):
        return self._completed_hours

    @property
    def progress(self):
        return (self._completed_hours / self.planned_hours) * 100


class DailyEntry:
    def __init__(self, hours, topic, present_students, total_students):
        self.hours = hours
        self.topic = topic
        self.present_students = present_students
        self.total_students = total_students
        self.timestamp = datetime.now()

    def attendance_rate(self):
        return (self.present_students / self.total_students) * 100


if __name__ == "__main__":
    # Super Admin
    super_admin = SuperAdmin("superadmin", "1234", "Kim", "admin@mail.com", None, "Owner", permission="ALL", lastlogin=datetime.now())

    # Create University + Admin
    uni, uni_admin = super_admin.create_university(
        "Hope Africa University",
        "uni_admin", "pass123",
        "UniAdmin", "uni@mail.com"
    )

    # Create Department
    telecom_dept = uni_admin.create_department("Telecommunications")
    uni.add_department(telecom_dept)
    uni_admin.add_department(telecom_dept) 

    # Create Head of Department
    hod = uni_admin.create_head_of_department(
        "hod1", "pass456", "HOD Name", "hod@mail.com", uni, performance_metrics={"rating": 4.5}
    )
    telecom_dept.head = hod

    # Create Class
    class_A = ClassGroup("BAC2 GGT A", 30)
    telecom_dept.add_class(class_A)

    # Create Course
    course = Course("Networking", "Patient ln", 60, class_A)
    class_A.add_course(course)

    # Create Delegate
    delegate = hod.create_delegate(
        "delegate1", "pass789", "Alice", "alice@mail.com", uni
    )
    hod.delegate = delegate 

    # Add Entry
    delegate.add_daily_entry(course, 3, "TCP/IP Introduction", 28)

    print(f"Delegate Stats: Entries: {delegate.entries_created}, Hours: {delegate.workload_hours}")
    print("Course Progress (%):", course.progress