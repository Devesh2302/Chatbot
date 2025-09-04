import math
import requests
response={
        "hi":"hello! How can I assist you.",
        "hello":"hello! how can I assist you.",
        "who are you": "I am a chat bot. I am here to assist you.",
        "who is devesh": "He has created me."        
    }
# used for API integration for dictionary words
def get_meaning(word):
 url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
 response=requests.get(url)

 if response.status_code== 200:
     data= response.json()
     meaning = data[0]["meanings"][0]["definitions"][0]["definition"]
     return meaning
 else:
     return"Sorry I could not find the meaning of the word"

#For Weather

def weather_(city):
    APIkey ="9b3d172c0717496babe1cd75df0ebdea"
    url2=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={APIkey}&units=metric"
    req = requests.get(url2)
    if req.status_code==200:
        data= req.json()
        main= data["main"]
        temp= main["temp"]
        humidity= main["humidity"]
        desc= data["weather"][0]["description"]
        return f"Weather in {city}: {desc}, Temp: {temp}°C, Humidity: {humidity}%"
    elif req.status_code==400 or req.status_code==404:
        return f"City {city} not found"
    else:
        return "Sorry, unable to fetch the weather right now."


def Nilay():
    print("hello! I am your Nilay how can I assist you.")
    print("type bye to exit")

    while True: 
        user_input = input("You: ").lower().strip() # when I wrote it like this it is a string data and calc would also be done on that
        if user_input == "bye" or user_input == "goodbye":
              print("goodbye! glad to talk to you")
              break        

        elif user_input=="ok"or user_input=="got it":
              print("Nilay: Great.Anything else I could do for you?")
              break
        elif user_input.startswith("define "):
            word= user_input.replace("define","").strip()
            if word:
               meaning= get_meaning(word)
               print(f"Nilay: Meaning of the word  is {meaning}")
            else:
               print("Nilay: Please provide a valid word to define") 
            continue

        elif user_input.startswith("weather in"):
            city= user_input.replace("weather in","").strip()
            if city:
                weather_info =weather_(city)
                print(f"Nilay: {weather_info}")
            else:
                print("Nilay: Unable to fetch weather of that area")    
            continue        
            
        # Maths calculation
        try:
            result = eval(user_input) 
            if isinstance(result, (int, float)):
                print(f"Nilay: The answer is {result}")
                continue  
        except:
            pass      
             
      #for dictionary questions
        for question,answer in response.items():
              if question in user_input:
                  print(f"Nilay:{answer}")  
                  break
        else:
             print("sorry unable to answer that")

Nilay()                        
