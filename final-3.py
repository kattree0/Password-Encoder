#imports
import random
import csv
import datetime

#browser shtuff
import pyautogui
import keyboard
import pyperclip
import time

#global variables
PATH = 'c:/Users/rober/Desktop/natalie stuff/CSE111/'
now = datetime.datetime.now()


def main():
    #The program does not give the user enough time to load the page, so the user must have it pulled up and ready before hand
    print("Please be at the page where you login beforehand.")

    #checks to see what the user would like to do
    make = input("do you want to make a new password, store an old one, or access one (<<old>> or <<new>> or <<access>>)") #rename me
    if (make.lower() == "old"):
        password = input("What password would you like me to store?")
        old_password(password)
    elif (make.lower() == "new"):
        new_password()
    elif (make.lower() == "access"):
        paste = input("Do you want the password pasted into the website for you or just pasted into the terminal here in this program? (<<website>> or <<terminal>>)")
        access_password(paste)
    else:
        make = input("try re-entering your response (why)")

    pass

#this generates a random character using ASCII values; type is for the kind of character(upper,lower,special, or number)
def gen_char(type):
    if (type == "u"):
       char = chr(random.randint(65,90)) 
    if (type == "l"):
        char = chr(random.randint(97,122))
    if (type == "n"):
        char = chr(random.randint(48,57))
    if (type == "sc"):
        char = chr(random.randint(32,47))

    return char

#this makes the password by generating random characters based on which point in the length it is currently at
def make_password(leng):

    password = []
    for i in range(leng):
        if (i%4 == 0):
            password.append(gen_char("l"))
        if (i%4 == 1):
            password.append(gen_char("sc"))
        if (i%4 == 2):
            password.append(gen_char("u"))
        if (i%4 == 3):
            password.append(gen_char("n"))

    random.shuffle(password)
    return password

#global variables for the encryption lists
shuffled = ['!', 'z', 'H', '%', 's', 'Z', 'C', '3', '[', 'X', 'M', 'K', 'W', 'u', ')', 'N', '1', '9', 'w', 'd', '8', 'k', '(', 'A', ':', '.', ';', '\\', '2', 'S', '/', 'T', 'b', 'D', 'G', 'P', 'p', '4', 'E', 'R', 'F', '$', 'Q', 'B', 'g', 'h', 'x', 't', '7', '_', 'y', 'i', 'j', 'L', 'Y', "'", 'a', '0', '&', '`', '=', 'e', 'n', 'o', 'q', 'O', 'm', ',', '*', 'U', ']', 'f', 'v', '?', '<', 'r', 'V', '+', 'I', 'J', '6', '#', '5', '-', '@', '>', '^', 'c', '"', 'l', '~']
shuffled2 = ['s', 'U', '9', 'E', 'h', 'T', 'C', 'Y', '5', 'A', 'X', 'a', 'g', 'y', 'q', '\\', ',', 'L', "'", 'S', 'r', ']', '$', ':', 'j', 'n', '!', '=', '8', '#', 'o', 'm', '7', 'F', '?', '@', ';', '2', 'z', '+', '*', 'k', '/', 'P', 'c', 'I', '[', 'b', 't', 'p', '>', 'd', 'V', '3', 'N', '1', 'K', 'W', 'e', 'v', 'R', '&', '`', 'Z', '0', '.', 'H', 'u', '(', '4', 'f', 'J', 'M', '6', '"', 'l', ')', '-', '<', '^', 'w', 'G', 'i', 'Q', 'x', '_', '%', 'O', 'B', 'D', '|']
normal = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', ':', ';', '<', '=', '>', '?', '@', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '[', '\\', ']', '^', '_', '`', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', ' ']

#A caesar cipher. It simply takes the password and replaces each letter with those that are in the same postion in another list
def encrypt(password):
    ePassword = []
   
   #this is to change which list it is encrpted by depending on the day of the week
    switcher = now.isoweekday()
    if (switcher%2 == 0):
        for i, number in enumerate(password):   
            index = normal.index(password[i])
            ePassword.append(shuffled[index])

    if (switcher%2 == 1):
        for i, number in enumerate(password):   
            index = normal.index(password[i])
            ePassword.append(shuffled2[index])
    
    return ePassword

#this stores the password into a csv file. It stores the name(or url) of the website, encrypted password, and the day of the week
def store(name,list_password):
    password = ''.join(list_password)
    row= [name,password,now.isoweekday()]

    with open(PATH+"passwords.csv", mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(row)
    pass

#same as encrpyter but backwords. It takes in the name that should be stored in the csv file
def decrypt(name):
    pass_row = None
    rPassword=[]

    #checks in the csv file
    with open(PATH+"passwords.csv", mode='r', newline='') as file:
      reader = csv.reader(file)

      for row in reader:
        if row[0] == name:
            pass_row = row
            break  

    #the decryption part
    if pass_row:
        epassword = list(pass_row[1])
        shuff_key = int(pass_row[2])%2
    

        if (shuff_key == 0):
          for i, number in enumerate(epassword):   
            index = shuffled.index(epassword[i])
            rPassword.append(normal[index])

        if (shuff_key == 1):
            for i, number in enumerate(epassword):   
                index = shuffled2.index(epassword[i])
                rPassword.append(normal[index])

    else:
        print(f"'{name}' not found in the CSV file.")
        rPassword.append("N/A")

    rPassword = ''.join(rPassword)
    return rPassword

#this copies the url from the user's webpage
#this fuction will cause the program to stop working if the user is not on the webpage
def copy():
    print("Please click onto your website")

    time.sleep(2)
    pyautogui.hotkey('ctrl', 'l')

    time.sleep(1)
    pyautogui.hotkey('ctrl', 'c')

    time.sleep(1)
    url = pyperclip.paste()

    return url
    #this was taken from chatgpt; I do know how everything works, I just needed it for the syntax

#this is for if a user would like to store an old password. It copies the url, encrypts the user's password, and stores the two
def old_password(password):

    url = copy()
    encryptd_password = encrypt(password)
    store(url,encryptd_password)

#this is for if a user would like to make a new password. It copies the url, generates and encrypts the user's password, and stores the two
def new_password():
    length = input("how long?")
    password = make_password(int(length))
    encryptd_password = encrypt(password)
    url = copy()
    store(url, encryptd_password)

#this acceses the user's password from the csv file, takin in whether or not the user wants their password pasted into the terminal or a website
def access_password(pastable):

    url = copy()
    password = decrypt(url)

    if (pastable.lower() == "website"):
        print("Please click on the password box in the next 5 seconds")
        time.sleep(4.5)
        pyperclip.copy(password)
        pyautogui.hotkey('ctrl', 'v')
    if (pastable.lower()=="terminal"):
        print(password)
    else:
        pastable = input("please re-enter your response")

main()