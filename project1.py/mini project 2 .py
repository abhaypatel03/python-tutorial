#create a conversational AI assistant using Python's core logic - string matching, functions, dictionaries, and loops.

import datetime
import time

name = input("enter your name:")
presenthour = datetime.datetime.now().hour

if 5 <= presenthour < 11:
    print("good morning", name)
elif 12 <= presenthour < 15:
    print("good afternoon", name)
elif 16 <= presenthour < 20:
    print("good evening", name)
else:21<=("GOOD NIGHT", name)

print("welcome to ai assistant")
print("type bye to exit")

responses = {
    "hello": "Hello! Kaise ho?",
    "hi": "Hi! Kaise ho?",
    "good morning": "Good Morning! Aaj ka din acha rahe!",
    "good afternoon": "Good Afternoon!",
    "good evening": "Good Evening!",
    
    "how are you": "Main theek hoon! Tum kaise ho?",
    "what are you doing": "Main tumse baat kar raha hoon!",
    
    "your name": "Mera naam Python Assistant hai",
    "who made you": "Mujhe Python se banaya gaya hai",
    
    "what is python": "Python ek programming language hai",
    "what is loop": "Loop ek code ko baar baar chalane ke liye use hota hai",
    "what is function": "Function code ka reusable block hota hai",
    "what is list": "List ek collection hota hai jisme multiple values store hoti hain",
    "what is dictionary": "Dictionary key aur value pair me data store karta hai",
    
    "tell me a joke": "Programmer ne girlfriend kyun chhodi? Kyunki usme too many bugs the 😂",
    
    "thank you": "Welcome!",
    "thanks": "Koi baat nahi!",
    
    "bye": "Goodbye!",
    "see you": "Phir milte hain!",
    "good night": "Good Night!"
}
def get_response(user_inout):
    if user_inout in responses:
        return responses[user_ibput]
    else:
        return "Sorry, main samjha nahi"
while True:
    user_input = input("you: ").lower()
    response = get_response(user_input)
    print("AI:", response)
    
    if user_input == "bye":
        break