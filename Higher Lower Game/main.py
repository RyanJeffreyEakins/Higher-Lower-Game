# Import Random Module, Import Art, and Incorporate Art into the "versus"
import random
from art import logo, vs
from game_data import data

def format_data(account):
    """This takes the data and makes it a string format for use in the statements"""
    account_name = account["name"]
    account_title = account["description"]
    account_location = account["country"]
    return f"{account_name}, {account_title}, {account_location}"

def check_followers(user_guess, a_followers, b_followers):
    """This checks for the follower counts between the random selected options."""
    if a_followers > b_followers:
        return user_guess == 'a'
    else:
        return user_guess == 'b'


print(logo)
score = 0
game_continue = True
print(f"Compare A: ")

# Generate a random account from the game data
account_b = random.choice(data)
# Make the game repeatable.
while game_continue:

    # Making account at position B become the next account at position A.
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}.")
    print(vs)
    print(f"Against B: {format_data(account_b)}.")

    # Ask user for a guess.

    guess =input("Who has more followers? Type 'A' or 'B': ").lower()

    # Clear the screen

    print("\n" * 20)
    print(logo)

    # - Get follower count of each account

    follower_account_a = account_a['follower_count']
    follower_account_b = account_b['follower_count']

    # Check if user is correct.
    is_correct = check_followers(guess, follower_account_a, follower_account_b)

# Give user feedback on their guess.
    # score keeping.
    if is_correct:
        score += 1
        print(f"You're right! Score: {score}.")
    else:
        print(f"Sorry, game's over. Final score: {score}.")
        game_continue = False