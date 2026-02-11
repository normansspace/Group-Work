from validation import validate_email

class Marks:
    def __init__(self, name, age, marks, email):
        self.name = name
        self.age = age
        self.set_marks(marks)
        self.email = email

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        try:
            marks = float(marks)
            if 0 <= marks <= 100:
                self.__marks = marks
            else:
                print("Marks must be between 0 and 100. Set to 0.")
                self.__marks = 0
        except ValueError:
            print("Marks must be a number. Set to 0.")
            self.__marks = 0

    def calculate_bonus(self):
        return self.__marks * 0.1

    def total_marks(self):
        try:
            return self.__marks + self.calculate_bonus()
        except ZeroDivisionError:
            print("Error: Division by zero in marks calculation")
            return self.__marks

    def passing_text(self):
        return "(Pass)" if self.__marks >= 50 else "(Fail)"

    def calculate_fees(self):
        return 0

    def grade_student(self):
        total = self.total_marks()
        if 80 <= total <= 100:
            return "A"
        elif 70 <= total <= 79:
            return "B"
        elif 60 <= total <= 69:
            return "C"
        elif 50 <= total <= 59:
            return "D"
        else:
            return "F"


class RegularStudent(Marks):
    def __init__(self, name, age, marks, email, regular_fees):
        super().__init__(name, age, marks, email)
        self.regular_fees = regular_fees

    def calculate_fees(self):
        return self.regular_fees


class ScholarshipStudent(Marks):
    def __init__(self, name, age, marks, email, scholarship_fees):
        super().__init__(name, age, marks, email)
        self.scholarship_fees = scholarship_fees

    def calculate_fees(self):
        try:
            return self.scholarship_fees * 0.5
        except ZeroDivisionError:
            print("Error calculating scholarship fees")
            return 0


students = []

for s in range(3):
    print(f"\nEnter details for student {s + 1}")

    try:
        name = input("Input your Name: ")
        age = int(input("Input your Age: "))
        if age <= 0:
            print("Age must be positive. Student skipped.")
            continue
    except ValueError:
        print("Invalid age input. Student skipped.")
        continue

    try:
        marks = float(input("Input your Marks: "))
    except ValueError:
        print("Invalid marks input. Student skipped.")
        continue

    email = input("Input your Email: ")
    if not validate_email(email):
        print("Invalid email. Student skipped.")
        continue

    st_type = input("Are you a Regular or Scholarship student? (r/s): ").lower()

    if st_type == "r":
        try:
            fees = float(input("Enter Regular fees: "))
            student = RegularStudent(name, age, marks, email, fees)
        except ValueError:
            print("Invalid fees. Student skipped.")
            continue

    elif st_type == "s":
        try:
            fees = float(input("Enter Scholarship fees: "))
            student = ScholarshipStudent(name, age, marks, email, fees)
        except ValueError:
            print("Invalid fees. Student skipped.")
            continue
    else:
        print("Invalid student type. Student skipped.")
        continue

    students.append(student)


print("\n----- STUDENT RESULTS -----")
for student in students:
    print("\nName:", student.name)
    print("Bonus:", student.calculate_bonus())
    print("Total Marks:", student.total_marks(), student.passing_text())
    print("Grade:", student.grade_student())
    print("Fees To Pay:", student.calculate_fees())




