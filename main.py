import json
import random
import string
from pathlib import Path

class Bank:
    database= 'data.json'
    data =[]
    try:
        if Path(database).exists:
           with open(database) as fs:
            data = json.loads(fs.read())
        else:
           print("No database file exists.")
    except Exception as err:
       print("An error occurred.")
    @classmethod
    def __update(cls):
       with open(Bank.database,'w') as fs:
          fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
       alpha=random.choices(string.ascii_letters,k=3)
       num=random.choices(string.digits,k=3)
       spchar=random.choices("!@#$%^&*",k=1)
       id=alpha+num+spchar
       random.shuffle(id)#we get a list as a result of shuffle
       return "".join(id)
       
      
    def CreateAccount(self):
        info={"Name": input("Enter Your Name :"),
              "Age" : int(input("Enter Your Age :")),
              "E-mail": input("Enter your e-mail:"),
              "Pin":input("Enter your 4 digit pin:"),
               "AccountNo": Bank.__accountgenerate(),
               "Balance":0}
        if info['Age']<18 or len(info['Pin'])!=4:
           print("Sorry we can't process your account opening application.")
        else:
            for i in info:
              print(f"{i}: {info[i]}")
            print("Your account has been created successfully.")
            print("Please note down your account number.")
            Bank.data.append(info)
            Bank.__update()
    
    def depositmoney(self):
       accnumber=input("Please enter your account number:")
       pin =(input("Please tell your pin:"))
       userData=[i for i in Bank.data if i['AccountNo'] ==accnumber and i['Pin']==pin]
       if userData==False:
          print("Sorry no data found.")
       else:
          amount=int(input("Enter the amount you want to deposit."))
          if(amount<0):
             print("Sorry we cant deposit this amount: ")
          else:
              
              userData[0]['Balance']+=amount
              Bank.__update()
              print("Your balance is updated. Thanks for visiting")

    def withdrawmoney(self):
       accnumber=input("Please enter your account number:")
       pin =(input("Please tell your pin:"))
       userData=[i for i in Bank.data if i['AccountNo'] ==accnumber and i['Pin']==pin]
       if userData==False:
          print("Sorry no data found.")
       else:
          amount=int(input("Enter the amount you want to withdraw:"))
          if(amount<0):
             print("Sorry we cant withraw this amount.")
          else:
              if(userData[0]['Balance']<amount):
                print("You don't have sufficient balance.")
              else:
                userData[0]['Balance']-=amount
                Bank.__update()
                print("Your balance is updated. Thanks for visiting")
    
    def showDetails(self):
       accnumber=input("Please enter your account number:")
       pin =(input("Please tell your pin:"))
       userData=[i for i in Bank.data if i['AccountNo']==accnumber and pin ==i['Pin']]
       if(userData==False):
          print("Sorry no data found.")
       for i in userData[0]:
          print(f"{i}:{userData[0][i]}")

    def showupdated(self):
       accnumber=input("Please enter your account number:")
       pin =(input("Please tell your pin:"))
       userData=[i for i in Bank.data if i['AccountNo']==accnumber and pin ==i['Pin']]
       
       
       if userData==False:
            print("No such user found.")
       else:
            print("Fill the details and skip if you don't wanna update.")
            newData={"Name":input("Enter Your Name or press enter to skip:"),
                     "E-mail":input("Enter Your Email or press enter to skip:"),
                     "Pin":input("Enter Your Pin or press enter to skip:")}
            if newData['Name']=='':
                newData['Name'] =userData[0]['Name']
            if newData['Pin']=='':
               newData['Pin'] =userData[0]['Pin']
            if newData['E-mail']=='':
               newData['E-mail'] =userData[0]['E-mail']
            newData['Age']=userData[0]['Age']
            newData['Balance']=userData[0]['Balance']
            newData['AccountNo']=userData[0]['AccountNo']

            for i in newData:
               if(newData[i]==userData[0][i]):
                  continue
               else:
                  userData[0][i]=newData[i]
                  Bank.__update()
                  print("Details updated successfully.")
    def delete(self):
       accnumber=input("Please enter your account number:")
       pin =(input("Please tell your pin:"))
       userData=[i for i in Bank.data if i['AccountNo']==accnumber and pin ==i['Pin']]
       
       
       if userData==False:
            print("No such user found.")
       else: 
            req=input("Do you want to delete your account [y/n]")
            if(req=='n'):
              print("Your Deletion Request has been terminated.")
            else:
            #   index= Bank.data.index(userData[0])
              Bank.data.pop(0)
              print("Account deleted successfully")
              Bank.__update()          

       





user = Bank()

print("Press 1 for creating an account")
print("Press 2 for depositing the money in the bank")
print("Press 3 for withdrawing the money from the bank")
print("Press 4 for details")
print("Press 5 for updating the details")
print("Press 6 for deletion of account")

check = int(input("Tell your response:-"))

if(check == 1):
    user.CreateAccount()

if(check == 2):
   user.depositmoney()

if(check == 3):
   user.withdrawmoney()

if (check==4):
   user.showDetails()

if(check==5):
   user.showupdated()

if(check==6):
   user.delete()
   