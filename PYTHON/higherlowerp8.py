import random

accounts = [
    {"name": "Instagram", "description": "social media platform", "country": "United States", "followers": 675},
    {"name": "Cristiano Ronaldo", "description": "footballer", "country": "Portugal", "followers": 650},
    {"name": "Taylor Swift", "description": "singer", "country": "United States", "followers": 280},
    {"name": "YouTube", "description": "video-sharing platform", "country": "United States", "followers": 300},
    {"name": "MrBeast", "description": "content creator", "country": "United States", "followers": 250},
    {"name": "National Geographic", "description": "magazine", "country": "United States", "followers": 290},
]


def display_account(account, label):
    print(
        f"{label}: {account['name']}, "
        f"a {account['description']} from {account['country']}"
    )


def play_game():
    score = 0
    account_a = random.choice(accounts)

    while True:
        account_b = random.choice(accounts)

        while account_b == account_a:
            account_b = random.choice(accounts)

        print("\n" + "=" * 40)
        display_account(account_a, "A")
        print("VS")
        display_account(account_b, "B")

        answer = input("\nWho has more followers? Type A or B: ").strip().upper()

        while answer not in ("A", "B"):
            answer = input("Please enter A or B: ").strip().upper()

        correct_answer = (
            "A"
            if account_a["followers"] > account_b["followers"]
            else "B"
        )

        if answer != correct_answer:
            print(f"\nWrong! Your final score was {score}.")
            break

        score += 1
        print(f"Correct! Current score: {score}")
        account_a = account_b


play_game()