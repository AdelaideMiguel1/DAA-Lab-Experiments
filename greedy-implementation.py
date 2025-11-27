def make_change(amount, coins):
  
    change = {}
    
    for coin in coins:
        if amount >= coin:
            num_coins = amount // coin
            
            change[coin] = num_coins
            
            amount -= num_coins * coin
            
    return change

available_coins = [50, 20, 10, 5, 1]

target_amount = 87

result = make_change(target_amount, available_coins)

print(f"To make change for {target_amount} cents, we use:")
for coin, count in result.items():
    print(f"- {count} x {coin}-cent coin")