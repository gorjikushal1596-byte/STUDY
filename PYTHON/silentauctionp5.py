#Silent auction project
import os
def find_winner(bids):
    highest_bid = 0
    winner = ""
    for bidder in bids:
        bid_amount = bids[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"Here are list of {bids}")                
    print(f"The winner is {winner} with a bid of ${highest_bid}")

bidder_data = {}
end_of_bidding = False
while not end_of_bidding:
    name = input("What is your name?: ")
    bid = int(input("What is your bid?: $"))
    bidder_data[name] = bid
    should_continue = input("Are there any other bidders? Type 'yes' or 'no'.\n")
    if should_continue.lower() == "no":
        end_of_bidding = True
        find_winner(bidder_data)
    elif should_continue.lower() == "yes":
        os.system('cls')    