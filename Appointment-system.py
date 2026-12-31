patient_appointments=[{"patient":"alex","doctor":"stark","date":"2026/12/20","time":"17:30","status":"scheduled"},
                     {"patient":"athena","doctor":"evans","date":"2026/12/23","time":"18:00","status":"completed"},
                     {"patient":"ethan","doctor":"joshua","date":"2026/12/26","time":"19:00","status":"cancelled"},
                     {"patient":"henry","doctor":"emery","date":"2026/11/03","time":"18:40","status":"hasn't come"},]
removed_appointments=[]
def show_appointments():
    print(patient_appointments)

def book_new_appointment():
    a=input("enter patient's name: ")
    b=input("enter doctor's name: ")
    c=input("enter appointment date: ")
    d=input("enter appointment time: ")
    t={"patient":a,"doctor":b,"date":c,"time":d,"status":"scheduled"}
    patient_appointments.append(t)
    print("new appointment was booked successfully")
    print()

def remove_appointment():
    a=input("enter the name of the patient whose appointment you want to remove: ")
    for i in patient_appointments:
        if i["patient"]==a:
            patient_appointments.remove(i)
            removed_appointments.append(i)
            print("it was removed successfully")
            print()
            break
    else:
        print("this name isn't there!")
        print()

def search():
    a=input("write the name of the patient: ")
    for i in patient_appointments:
        if i["patient"]==a:
            print(i)
            print()
            break
    else:
        print("this patient isn't there")
        print()

def search_doctor():
    a=input("write the name of the doctor: ")
    for i in patient_appointments:
        if i["doctor"]==a:
            print(i)
            print()
            break
    else:
        print("this doctor isn't there")
        print()

def edit_appointment_date():
    a=input("enter the name of the patient whose appointment date you want to edit: ")
    b=input("enter new date: ")
    for i in patient_appointments:
        if i["patient"]==a:
            i["date"]=b
            print("it was edited successfully!")
            print()
            break
    else:
        print("this patient isn't there")
        print()

def edit_appointment_time():
    a=input("enter the name of the patient whose appointment time you want to edit: ")
    b=input("enter new time: ")
    for i in patient_appointments:
        if i["patient"]==a:
            i["time"]=b
            print("it was edited successfully!")
            print()
            break
    else:
        print("this patient isn't there")
        print()

def show_number_of_all_appointments():
    y=0
    for i in patient_appointments:
        y+=1
    print(f"the number of all appointments: {y}")

def show_removed_appointments():
    print(removed_appointments)
    print()

def exitt():
    exit()

while True:
    print("1:show all appointments")
    print("2:book new appointment")
    print("3:remove appointment")
    print("4:search the name of the patient")
    print("5:search appointment by the name of the doctor")
    print("6:edit appointment's date")
    print("7:edit appointment's time")
    print("8:show the number of all appointments")
    print("9:show  appointments removed")
    print("10:exit")
    a=int(input("choose option: "))
    if a==1:
        show_appointments()
    elif a==2:
        book_new_appointment()
    elif a==3:
        remove_appointment()
    elif a==4:
        search()
    elif a==5:
        search_doctor()
    elif a==6:
        edit_appointment_date()
    elif a==7:
        edit_appointment_time()
    elif a==8:
        show_number_of_all_appointments()
    elif a==9:
        show_removed_appointments()
    elif a==10:
        exitt()
    else:
        print("this option isn't there")
        print()
