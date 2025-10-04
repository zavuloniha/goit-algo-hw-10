
from greedy import find_coins_greedy
from dynamic import find_min_coins
import timeit



if __name__ == '__main__':
    cases = [([50, 25, 10, 5, 2, 1], 137),
             ([10, 6, 1], 12),
             ([25, 10, 5, 2, 1], 485910)]
    functions = [find_coins_greedy, find_min_coins]

    for coins, cash_amount in cases:
        print(f"\n\tCase for {coins} and sum: {cash_amount}")
        for fun in functions:
            time = timeit.timeit(lambda: fun(cash_amount, coins), number=10)
            print("Result for {}: {}".format(fun.__name__, fun(cash_amount, coins)))
            print("Time taken for {}: {:.6f} seconds".format(fun.__name__, time))