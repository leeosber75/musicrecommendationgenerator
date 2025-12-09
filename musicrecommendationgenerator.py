genres = {
    "lofi": ["Joakim Karud", "Nujabes", "idealism", "Jinsang"],
    "pop": ["Ariana Grande", "Dua Lipa", "Harry Styles", "Olivia Rodrigo"],
    "indie_rock": ["The 1975", "Arctic Monkeys", "Phoebe Bridgers", "Tame Impala"],
    "edm": ["Calvin Harris", "Zedd", "Martin Garrix", "David Guetta"],
    "folk": ["Mumford & Sons", "Bon Iver", "Vance Joy", "The Lumineers"],
    "classic_rock": ["Queen", "Fleetwood Mac", "Led Zeppelin", "The Beatles"],
    "rap": ["Kendrick Lamar", "J. Cole", "Drake", "Meek Mill", "YFN Lucci"],
    "jazz": ["Miles Davis", "John Coltrane", "Herbie Hancock", "Nina Simone"]
}

traits = {
    "energy": 50,
    "valence": 50,
    "socialness": 50,
    "nostalgia": 50,
    "complexity": 50,
    "planning": 50
}

print("Hello User! I'm your virtual assistant, Today I'll be helping you find your musical vibe!")

name = input("What is your name? ")
print(f"Hello, {name}! It's very nice to meet you. Let's find your sound!")

age = int(input("How old are you? "))
# Intro, Gathering data about user's age
if age < 25:
    print("I'm thinking you might prefer something new!")
    traits["nostalgia"] -= 15
elif age > 40:
    print("You might prefer something more old school!")
    traits["nostalgia"] += 15
else:
    print("You probably enjoy a mix of modern and older sounds.")

# Questions about the users personality 

print("\nHow would you describe yourself to others?")
print("1 - To myself\n2 - Loves to party\n3 - Loves hanging with friends")
personality = input("Enter 1, 2, or 3: ")

if personality == "1":
    traits["energy"] -= 20
    traits["socialness"] -= 10
elif personality == "2": 
    traits["energy"] += 20
    traits["socialness"] += 20
elif personality == "3": 
    traits["socialness"] += 15
    traits["valence"] += 10

# Vibe Preference 
print("\nWhat's your vibe?")
print("1 - Calm\n2 - Cozy\n3 - Melancholy")
vibe = input("Enter 1, 2, or 3: ")

if vibe == "1":
    traits["energy"] -= 15
    traits["valence"] += 10
elif vibe == "2": 
    traits["energy"] -= 10
    traits["nostalgia"] += 10
elif vibe == "3": 
    traits["valence"] -= 20
    traits["complexity"] += 10

#Extra Traits 

print("\nAre you more of a go with the flow person, or a planner?")
print("1 - Go with the flow\n2 - Planner")
style = input("Enter 1 or 2: ")

if style == "1":
    traits["planning"] -= 10
else:
    traits["planning"] += 10
    traits["complexity"] += 10

# Gathering results
genre = "rap"

if traits["energy"] < 40 and traits["valence"] < 50:
    genre = "lofi"
elif traits["energy"] > 70 and traits["socialness"] > 60:
    genre = "pop"
elif traits["nostalgia"] > 70:
    genre = "classic_rock"
elif traits["planning"] > 60 and traits["energy"] < 50:
    genre = "jazz"
elif traits["energy"] > 70 and traits["socialness"] > 50:
    genre = "rap"
elif traits["socialness"] < 40:
    genre = "folk"

# Music Recommendations

print("\n Your Music Results are IN!")
print(f"Energy: {traits['energy']} | Mood: {traits['valence']} | Social: {traits['socialness']}")
print(f"Based on the responses you gave you give off a '{genre}' vibe!")
print("You may enjoy listening to these artists: ")
for artist in genres[genre]:
    print(f"- {artist}") 
