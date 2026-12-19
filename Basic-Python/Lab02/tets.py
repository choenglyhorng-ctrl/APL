
print('---------------Input data--------------')
id = input("Enter your Id : ")
Userame = input("Enter your UserName : ")
Password = input("Enter your Password : ")


# if (Userame == "Choeng Lyhorng" and Password == "Lyhorng@"):
#     print("Login successfully.")
# elif (Userame != "Choeng Lyhorng" and Password != "Lyhorng@"):
#     print("Login not success,Pleace try again.")

if (Userame == "Choeng Lyhorng" and Password == "Lyhorng@"):
    print("Login successfully.")
    if (Userame != "Choeng Lyhorng"):
        print("Incorrect Username.")
    elif (Password != "Lyhorng@"):
        print("Incorrect Passwoord.")
elif (Userame != "Choeng Lyhorng" and Password != "Lyhorng@"):
    print("Login not success!!! ,Pleace try again.")

print(' ')
print('-----------------Output---------------')
print("ID : " ,id)
print("Username : " ,Userame)
print("Password : " ,Password)

