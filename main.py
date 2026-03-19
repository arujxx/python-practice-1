sn=input("Enter student name:")
mg=float(input("Enter Math grade:"))
phg=float(input("Enter Physics grade:"))
pyg=float(input("Enter Python grade:"))



avg=(mg+phg+pyg)/3
if avg>=90:
    scholarship=35000
else:
    scholarship=0

gpa=avg/25

print("=" * 30)
print("STUDENT REPORT CARD")
print("==============================")
print("Student:", sn)
print("Math:", mg)
print("Physics:", phg)
print("Python:", pyg)
print("-" * 30)
print("Average:", round(avg, 2))
print("GPA:", round(gpa, 2))
print("Scholarship:", scholarship, "KZT")
print("=" * 30)
print("Scholarship granted:", avg>=90)
print("Perfect score:", avg==100)
