name = input("Full Name: ")
address = input("Address:")
age = int(input("Age:"))

print("Courses:")
print("1. BSCS")
print("2. BSIT")
course_choice = input("Select Course (1 or 2):")

if course_choice =="1":
	course = "BSCS"
elif course_choice =="2":
	course = "BSIT"
else:
	course = "Invalid Course"

subjects = int(input("Number of subjects: "))
rate = 2500
total = subjects * rate
print("\n  ENROLLMENT SUMMARY" )
print("Name:",name)
print("Adress:", address)
print("Age:", age)
print("Course:", course)
print("Subjects:", subjects)
print("Total payment:", total)
print ("feature update")
