#Max Hoffner
#3/19/2026


#1. Basic Selection Structure
#age = int(input("Enter your age: "))

#if age >= 16:
#    print("You are old enough to get a driver's permit.")
#else:
#    print("Sorry, you are too young to drive.")


#2. Relational Comparison Operators
#num1 = float(input("Enter the first number: "))
#num2 = float(input("Enter the second number: "))

#print(f"{num1} == {num2}: {num1 == num2}")
#print(f"{num1} != {num2}: {num1 != num2}")
#print(f"{num1} < {num2}: {num1 < num2}")
#print(f"{num1} > {num2}: {num1 > num2}")
#print(f"{num1} <= {num2}: {num1 <= num2}")
#print(f"{num1} >= {num2}: {num1 >= num2}")


#3. AND Logic
#score = int(input("Enter your test score: "))
#attendance = int(input("Enter your attendance percentage: "))

#if score >= 70 and attendance >= 80:
#    print("You passed the course.")
#else:
#    print("You did not pass the course.")


#4. OR Logic
#has_student_id = input("Do you have a student ID? (yes/no): ").lower()
#has_library_card = input("Do you have a library card? (yes/no): ").lower()

#if has_student_id == "yes" or has_library_card == "yes":
#    print("You may enter the library.")
#else:
#    print("You need a student ID or library card to access the library.")


#5. NOT Logic
#is_banned = input("Are you banned from the system? (yes/no): ").lower()

#if not is_banned == "yes":
#    print("You may access the system.")
#else:
#    print("Access denied due to your ban.")


#6. Combining AND/OR with Precedence
gpa = float(input("Enter your GPA: "))
volunteer_hours = int(input("Enter your volunteer hours: "))
leadership = input("Do you hold a leadership role? (yes/no): ").lower()

if gpa >= 3.5 and (volunteer_hours >= 50 or leadership == "yes"):
    print("You qualify for the scholarship.")
else:
    print("You do not qualify for the scholarship.")