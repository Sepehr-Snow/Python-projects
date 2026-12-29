a=int(input("please enter work hours: "))
b=int(input("salary per hour: "))
salary_plus=0
if 0<a<=40:
    salary=a*b
elif a>40:
    salary=40*b
    salary_plus=(a-40)*b*1.5
final_salary=salary if 0<a<=40 else salary+salary_plus
print(f"hours work: {a}")
print(f"salary: {salary}")
print(f"overtime pay: {salary_plus:.0f}")
print(f"employee's final salary: {final_salary:.0f}")
