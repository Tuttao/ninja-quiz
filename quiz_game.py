print("Welcome to my Ninja Q&A!")

playing = input("Can we continue? ")

if playing.lower() != "yes":
    quit()

print("Nice! Let's start")
score = 0

answer = input("What is the name of the female ninja? ").lower()
if answer == "kunoichi":
    print('Correct!')
    score += 1
else: 
    print("Wrong! The correct answer is: Kunoichi")

answer = input("Ninjas, or Shinobi, developed mainly in which country? ").lower()
if answer == "japan":
    print('Correct!')
    score += 1
else: 
    print("Wrong! The correct answer is: Japan")

answer = input("What is the name of the traditional throwing star used by ninjas? ").lower()
if answer == "shuriken":
    print('Correct!')
    score += 1
else: 
    print("Wrong! The correct answer is: Shuriken")

answer = input("What is the name of the ninja sword? ").lower()
if answer in ["katana", "ninjato"]:
    print('Correct!')
    score += 1
else:
    print("Wrong! The correct answer is: Katana or Ninjato")

if score == 0:
    print(f"Explorer 🧭: You got {score}/4, has not yet set foot on the path of shadows.")

if score == 1:
    print(f"Acolyte 🌱: You got {score}/4, has taken the first steps into the ninja arts.")

if score == 2:
    print(f"Shinobi 🐱‍👤: You got {score}/4, skilled in the basic techniques of stealth and combat.")

if score == 3:
    print(f"Sensei 🥋: You got {score}/4, elite ninja, master of strategy and deception.")

if score == 4:
    print(f"Master of Shadows 👥: You got {score}/4, legendary ninja, a true master of forbidden jutsu!")

else:
    print("⚠ Forbidden jutsu detected! The shadows tremble...")