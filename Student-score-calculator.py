a=int(input("please enter number of students of class: "))
points_of_class=[]
accepted=[]
rejected=[]
for i in range(1,a+1):
    point=int(input("please enter point of student: "))
    points_of_class.append(point)
    if point>=10:
        accepted.append(point)
    elif point<10:
        rejected.append(point)
total_class_scores=sum(points_of_class)
average_class_scores=total_class_scores/len(points_of_class)
number_of_accepted=len(accepted)
number_of_rejected=len(rejected)
print(f"number of accepted students:{number_of_accepted}")
print(f"number of rejected students:{number_of_rejected}")
print(f"average of class scores:{average_class_scores:.0f}")
