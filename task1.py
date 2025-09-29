def find_coins_greedy(amount, coins=[50, 25, 10, 5, 2, 1]):
    """
    Жадібний алгоритм видачі решти.
    Повертає словник {монета: кількість}.
    """
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount, coins=[50, 25, 10, 5, 2, 1]):
    """
    Алгоритм динамічного програмування для пошуку мінімальної кількості монет.
    Повертає словник {монета: кількість}.
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    last_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    # Відновлення складу монет
    res = {}
    curr = amount
    while curr > 0:
        c = last_coin[curr]
        res[c] = res.get(c, 0) + 1
        curr -= c
    return res


if __name__ == "__main__":
    amount = 113
    print("Greedy:", find_coins_greedy(amount))
    print("DP:", find_min_coins(amount))
