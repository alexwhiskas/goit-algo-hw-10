import time
from typing import Dict, Tuple, List

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> Tuple[Dict[int, int], dict]:
    result: Dict[int, int] = {}
    stats = {"checks": 0, "dispenses": 0}

    for coin in COINS:
        stats["checks"] += 1
        cnt = amount // coin
        if cnt > 0:
            result[coin] = cnt
            stats["dispenses"] += cnt
            amount -= coin * cnt
    return result, stats


def find_min_coins(amount: int) -> Tuple[Dict[int, int], dict]:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    prev = [0] * (amount + 1)

    stats = {"checks": 0, "updates": 0}

    for i in range(1, amount + 1):
        for coin in COINS:
            stats["checks"] += 1
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev[i] = coin
                stats["updates"] += 1

    result: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        c = prev[cur]
        result[c] = result.get(c, 0) + 1
        cur -= c
    return result, stats


def analyze_algorithms(amount: int):
    # Greedy
    t0 = time.perf_counter()
    greedy_res, g_stats = find_coins_greedy(amount)
    g_time = time.perf_counter() - t0

    # DP
    t0 = time.perf_counter()
    dp_res, d_stats = find_min_coins(amount)
    d_time = time.perf_counter() - t0

    return {
        "amount": amount,
        "greedy_res": greedy_res,
        "dp_res": dp_res,
        "greedy_time": g_time,
        "dp_time": d_time,
        "greedy_checks": g_stats["checks"],
        "greedy_dispenses": g_stats["dispenses"],
        "dp_checks": d_stats["checks"],
        "dp_updates": d_stats["updates"],
        "same_result": greedy_res == dp_res,
    }


def run_comparison(amounts: List[int]):
    rows = [analyze_algorithms(a) for a in amounts]

    print("=== 📊 ПОРІВНЯННЯ АЛГОРИТМІВ ===\n")
    print(f"{'Сума':>6} | {'G checks':>8} | {'G coins':>7} | {'DP checks':>10} | {'DP updates':>10} | {'t(G)':>9} | {'t(DP)':>9} | {'Однаковий результат':>9}")
    print("-" * 92)
    for r in rows:
        print(
            f"{r['amount']:6d} | "
            f"{r['greedy_checks']:8d} | "
            f"{r['greedy_dispenses']:7d} | "
            f"{r['dp_checks']:10d} | "
            f"{r['dp_updates']:10d} | "
            f"{r['greedy_time']:.6f} | "
            f"{r['dp_time']:.6f} | "
            f"{'✅ ТАК' if r['same_result'] else '⚠️НІ'}"
        )

    print("\n=== 🧠 ВИСНОВКИ ===")
    for r in rows:
        print(
            f"\nСума {r['amount']}: "
            f"Greedy видав монет: {r['greedy_dispenses']} (checks={r['greedy_checks']}), "
            f"DP updates={r['dp_updates']} із {r['dp_checks']} checks. "
            f"t(G)={r['greedy_time']:.6f}s, t(DP)={r['dp_time']:.6f}s. "
            f"Результати {'однакові' if r['same_result'] else 'різні'}."
        )

    print(
        "\n💡 Пояснення:\n"
        "- У Greedy кількість *перевірок* номіналів стала (len(COINS)), але кількість *виданих монет* (dispenses) залежить від суми.\n"
        "- У ДП *checks* зростають як n*A, а *updates* показують реальну корисну роботу алгоритму.\n"
    )


if __name__ == "__main__":
    test_amounts = [37, 113, 289, 473, 918, 21853]
    run_comparison(test_amounts)