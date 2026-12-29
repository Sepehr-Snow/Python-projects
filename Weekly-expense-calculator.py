weekdays=["saturday","sunday","monday","tuesday","wednesday","thursday","friday"]
n=[]
for i in weekdays:
    a=int(input(f"please enter cost of {i}: "))
    n.append(a)
total=sum(n)
average=total/len(n)
n.sort(reverse=True)
most=n[0]
print(f"total costs of week:{total}")
print(f"average daily cost:{average:.0f}")
print(f"highest recorded cost:{most}")
