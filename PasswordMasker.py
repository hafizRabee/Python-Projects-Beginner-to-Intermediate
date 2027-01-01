def passwordmasker(password, maskcharacter):
    print("masked password:", end="")
    for i in range(len(password)):
        print(f"{maskcharacter}", end="")
    print(f"\npassword length:{len(password)}")
        
password = input("enter password:")
maskcharacter = input("enter  mask character:")
passwordmasker(password, maskcharacter)
