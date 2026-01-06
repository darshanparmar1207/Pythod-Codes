import random
print("WELCOME TO THIS BOT  ")

greetings = {
    "hello": ["Hello!", "Hi!", "Hey there!"],
    "hi": ["Hi!", "Hey!", "Hello!"],
    "hey": ["Hey there!", "Hello!", "Hi!"],
    "how are you": ["I'm doing well, thank you!", "I am BOT, thanks for asking!"],
    "what's up": ["Not much, how about you?", "Just chatting with you!"],
    "good morning": ["Good morning!", "Morning!", "Top of the morning to you!"],
    "good afternoon": ["Good afternoon!", "Afternoon!", "Hope you're having a good day!"],
    "good evening": ["Good evening!", "Evening!", "How's your evening going?"],
    "good night" : ["good night", "sweet dream" ],
    "hmm":["nice"],
    "ok":["hmm"],
    "thankyou":["welcome"],
    "thanks":["Any Time "],
    "bye ":["see ya later"],
    "sorry":["its ok"],
    "no problem":["it's ok"],
    "i am learn a python":["how can help a your python program"],
    "no":["ok"],
    "sure":["which about a python "],
    "python is a programing language":["Yes Python Is A Programing Language"],
    "who is a PM of india":["The PM is Narendra Modi"],
    "error in some code":["I help to you :Which language? "],

    
        
}



def get_random_response(responses):
    return random.choice(responses)


print("BOT : Hello! How can I assist you today?")
while True:
    user_input = input("You: ").lower()
    if user_input == "quit":
        break

  
    matched_greeting = False
    for greeting in greetings:
        if greeting in user_input:
            response = get_random_response(greetings[greeting])
            matched_greeting = True
            break

    if not matched_greeting:
        response = " I'm sorry, I didn't understand that."

    print("BOT ", response)
    