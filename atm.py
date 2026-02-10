amt=100000
print("Menu:")
print("1.Withdraw\n2.Enquiry")
ch=int(input("Enter choice:"))
if ch==1:
    wamt=int(input("Enter amount to be withdrawn:"))
    if wamt>amt:
        print("Insufficient balance")
        print("Available balance in your account:",amt)
    else:
        print("Amount withdrawn:",wamt)
        amt=amt-wamt
        print("Balance available=",amt)
elif ch==2:
    print("Available balance:",amt)
else:
    print("Invalid option")
print("Thank you for banking with us!!!")