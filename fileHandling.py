from pathlib import Path
import os

def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1} : {item}")

def createfile():
    readfileandfolder()
    
    try:
        name = input("Please tell your file name: ")
        p = Path(name)
        
        if not p.exists() and p.is_file:
            with open(p, 'w') as fs:
                data = input("What do you want to write: ")
                fs.write(data)
            print(f"FILE '{name}' created successfully.")
        else:
            print("File already exists.")
            
    except Exception as err:
        print(f"An error occurred: {err}")


def readfile():
    readfileandfolder()
    
    try:
        name = input("Please tell your file name: ")
        p = Path(name)
        
        if p.exists() and p.is_file:
            with open(p, 'r') as fs:
                data =fs.read()
            print(f"FILE '{name}' read successfully.")
            
    except Exception as err:
        print(f"An error occurred: {err}")

def update():
    name = input("Please tell your file name: ")
    p = Path(name)
    try:
        if p.exists and p.is_file:
         print("Enter 1 for renaming :") 
         print("Enter 2 for overwriting : ") 
         print("Enter 2 for appending : ") 
         res=int(input("Enter your response:")) 
         if res==1: 
          name2=input("Enter name you want to change:") 
          p2=Path(name2) 
          p.rename(p2)
         if res==2:
             with open(p, 'w') as fs:
                data = input("What do you want to overwrite: ")
                fs.write(data)

        if res==3:
             with open(p, 'a') as fs:
                data = input("What do you want to append: ")
                fs.write(" "+data)
    except Exception as err:
        print(f"An error occurred: {err}")

def delete():
    readfileandfolder()
    try:
        name = input("Please tell your file name: ")
        p = Path(name)
        
        if p.exists() and p.is_file:
           os.remove(p)
           print(f"File {name} removed successfully.")
        
    except Exception as err:
        print(f"An error occurred: {err}")

        
print("press 1 for creating a file.")
print("press 2 for reading a file.")
print("press 3 for updating a file")
print("press 4 for the deletion of a file")

check = int(input("Enter number: "))

if check == 1:
    createfile()

if check ==2:
    readfile()

if check == 3:
    update()

if check ==4:
  delete()