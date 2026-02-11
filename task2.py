def dict():
    path = input("Enter CSV path: ")
    file = open(path, 'r')
    lines = file.readlines()
    file.close()
    key = lines[0].strip().split(',')
    print(key)

    rowd = {head:[] for head in key} 

    for l in lines[1:]:
        value = l.strip().split(',')

        for head, val in zip(key, value):
            rowd[head].append(val)

    return rowd    


if __name__ == "__main__":
    print("Welcome to ABC company")

    db= dict()
   #print(db)


    print("Menu\n1. Login \n2. Register : ")
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        username= input("Enter username: ")
        password = input("Enter password: ")
        for i in range(len(db["Name"])):
            if db["Name"][i] == username and db["Password"][i] == password:
                print("Login successful")
                if db["Status"][i] == "1": 
                    print("Active member")
                    print("Welcome HOME!")
                else:
                    print("Account Disabled or Inactive member")
                    print("Please contact support for assistance.")
                break
        else:
            print("Invalid username or password.")
            print("Try again with correct credentials")

    if ch == 2:
        name = input("Enter name: ")
        password = input("Enter password: ")

        db["Name"].append(name)
        db["Password"].append(password)
        db["Status"].append("1")

        print("Registration successful")