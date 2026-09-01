import random

def flag_quiz_game():
    # เลือกมา 5 ประเทศ
    flags = {
        "🇹🇭": ["thailand", "ไทย", "ประเทศไทย"],
        "🇯🇵": ["japan", "ญี่ปุ่น"],
        "🇺🇸": ["usa", "us", "america", "อเมริกา"],
        "🇬🇧": ["uk", "england", "อังกฤษ"],
        "🇰🇷": ["south korea", "korea", "เกาหลีใต้"]
    }

    score = 0
    items = list(flags.items())
    random.shuffle(items)

    print("🏆 === Emoji Flag Quiz (5 Questions) === 🏆\n")

    for flag, answers in items:
        user_input = input(f"❓ ธงชาตินี้คือประเทศอะไร {flag} : ").strip().lower()

        if user_input in answers:
            print(f"✨ ถูกต้องครับ! 🎉\n")
            score += 1
        else:
            print(f"❌ ผิดครับ! คำตอบคือ {answers[1]}\n")

    print(f"🏁 จบเกม! คุณได้คะแนน: {score}/5 คะแนน ⭐")

if __name__ == "__main__":
    flag_quiz_game()
