a=int(input("please enter purchase amount: "))
if a<1000000:
    darsad_takhfif=0
elif 1000000<=a<=3000000:
    darsad_takhfif=0.1
elif a>3000000:
    darsad_takhfif=0.2
discount_amount=a*darsad_takhfif 
final_amount_payable=a-discount_amount
print(f"initial value= {a}")
print(f"discount amount= {discount_amount}")
print(f"final amount payable= {final_amount_payable}")
