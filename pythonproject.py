# AI study Buddie - Rule based chat bot 

import datetime
import time

name = input("enter your name :")
persent_hour =datetime.datetime.now().hour

if persent_hour <=11:
    print("Good moring ,",name)

elif 11<= persent_hour <=17 :
    print("Good afternoon, ",name)
elif 17 <= persent_hour <=20 :
    print("Good evening ,",name)
else :
    print("Good night , ",name)

    
print("Welcome to Your Edeath Chatbot ")

# Chatbot Memory creation [dictionary of responases ]

responses= {
    "hello":"hii, Welcome . how i can help you ",
    "how are you ": "I am fine . Thank you ", 
    "who are you ":"I am smart AI chatbot ",
    "motivate me ": " Keep going , every bug of your project makes you better  coder ",
    "happy ":"great to hear that ",
    "opretor kya hota hai ": "opretor bhaut saree hote hai jase ki arthmathtical opretor like +,- ....",
    "functions kya hote hai ": "function jase ki def ek function uska matlab defenation function "
}

# Take user input 
def getresponases(userquestion):
    userquestion= userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]

    return "i am not able answer this question right now . i am in learing period "

while True :
    userinput = input("please ask your quenstion: ")
    reply = getresponases(userinput)
    print("mera jawab :", reply )
    if "bye" in userinput.lower():
        break


