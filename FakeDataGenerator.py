from faker import Faker
fake=Faker()
try:
  profilenumber=int(input("How many profiles do you want?"))
  if(profilenumber<=0):
    print("please enter a positive number:")
  else:
   with open("fake_users.txt", "w") as file:
     for i in range(1,profilenumber+1):
      file.write(f"======profile{i}======\n")
      name=fake.name()
      file.write(f"Name: {name}\n")
      email=fake.email()
      file.write(f"Email: {email}\n")
      phonenumber=fake.phone_number()
      file.write(f"PhoneNumber: {phonenumber}\n")
      Address=fake.address()
      file.write(f"Address: {Address}\n")
      city=fake.city()
      file.write(f"City: {city}\n")
      username=fake.user_name()
      file.write(f"Username: {username}\n")
      country=fake.country()
      file.write(f"country: {country}\n")
      job=fake.job()
      file.write(f"job: {job}\n")
      company=fake.company()
      file.write(f"company: {company}\n")
      website=fake.url()
      file.write(f"website: {website}\n")
      Gender=fake.random_element(elements=("Male","Female"))
      file.write(f"Gender: {Gender}\n")
      BloodGroup=fake.random_element(elements=("A+", "B+", "O+", "AB+"))                          
      file.write(f"BloodGroup: {BloodGroup}\n")
      Age=fake.random_int(min=18,max=60)
      file.write(f"Age: {Age}\n")
      DateOfBirth=fake.date_of_birth()
      file.write(f"DateOfBirth: {DateOfBirth}\n")
      file.write("========================\n")
except ValueError:
  print("please enter a number")




