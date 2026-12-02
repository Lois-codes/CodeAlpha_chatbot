name = input("Bot: What's your name?: ")
print ("Nice to meet you,", name)
while True: 
    user= input("You: "). lower().strip("?!.,'")
    if user in ("hello", "hey", "hi"):
      print("Bot: Hi!")
    elif user == "how are you":
      print("Bot: I'm good, thanks!")
    elif user in ("bye","goodbye"):
      print("Bot: Goodbye,", name)
      break
    elif user == "whats your name":
      print("Bot: I'm ChatBot!")
    elif user == "nice to meet you too":
      print("Bot: Okkk!")
    else:
      print("Bot: Sorry, I don't get you!")