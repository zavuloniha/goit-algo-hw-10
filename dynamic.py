
coins = {1: 1, 2: 1, 10: 1, 50: 2}
def find_min_coins(sum_, coins):
    min_coins_required = [0] + [float("inf")] * sum_
    last_coin_used = [0] * (sum_ + 1)

    for s in range(1, sum_ + 1):
        for coin in coins:
            if s >= coin and min_coins_required[s - coin] + 1 < min_coins_required[s]:
                min_coins_required[s] = min_coins_required[s - coin] +1
                last_coin_used[s] = coin
    # print(min_coins_required)
    # print(last_coin_used)

    count_coins = {}
    current_sum = sum_
    while current_sum > 0:
        coin = last_coin_used[current_sum]
        count_coins[coin] = count_coins.get(coin, 0) + 1
        current_sum = current_sum - coin
    #return count_coins
    coins_count_ordered = {coin: count_coins.get(coin, 0) for coin in coins if coin in count_coins}
    return coins_count_ordered#, last_coin_used



if __name__ == "__main__":
    result = find_min_coins(113)
    print(result)
