a=int(input("please enter number of sales: "))
total=[]
more_than_500=0
less_than_or_equal_to_500=0
for i in range(1,a+1):
    b=int(input("sales amount: "))
    total.append(b)
    if b>500:
        more_than_500+=1
    elif b<=500:
        less_than_or_equal_to_500+=1
total_daily_sales=sum(total)
average=total_daily_sales/len(total)
print(f"total daily sales: {total_daily_sales}")
print(f"number of sales more than 500: {more_than_500}")
print(f"number of sales less than or equal to: {less_than_or_equal_to_500}")
print(f"average of sale amount: {average:.0f}")
