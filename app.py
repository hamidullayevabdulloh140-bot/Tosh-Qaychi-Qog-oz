import random

print("Tosh ✊ | Qaychi ✌️ | Qog‘oz ✋")
print("Tanlang: tosh, qaychi yoki qogoz")

game = int(input("Nechta o'yin: "))

for choice in range(game):
    user = input("Sizning tanlovingiz: ").lower()
    choices = ["tosh", "qaychi", "qog'oz"]
    computer = random.choice(choices)
    print(f"Kompyuter tanladi: {computer}")
    
    if user not in choices:
        print("❌ Noto‘g‘ri tanlov!")
    elif user == computer:
        print("🤝 Durrang!")
    elif ((user == "tosh" and computer == "qaychi") or
        (user == "qaychi" and computer == "qogoz") or
        (user == "qogoz" and computer == "tosh")
    ):
        print("🎉 Siz yutdingiz!")
    else:
        print("😢 Kompyuter yutdi!")