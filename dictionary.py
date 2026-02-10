Emp = {"Name": ['Sri', 'Goutham', 'James'], "Salary": [10, 20, 30]}
name = input("Enter name: ").strip()
if name in Emp["Name"]:
    ind = Emp["Name"].index(name)
    salary = Emp["Salary"][ind]
    print(f"{name}'s salary is {salary}")
    if salary < 15:
        print("False")
    else:
        print("True")
else:
    print("Not our employee!")