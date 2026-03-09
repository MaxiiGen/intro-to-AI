from itertools import combinations

def get_freq(transactions, min_sup):
    items = set(i for t in transactions for i in t)
    results = []
    for r in range(1, 3):
        for combo in combinations(items, r):
            sup = sum(1 for t in transactions if set(combo).issubset(t)) / len(transactions)
            if sup >= min_sup:
                results.append((set(combo), sup))
    return results

print("A-PRIORI ALGORITHM: MARKET BASKET ANALYSIS")
print("=" * 45)

# Example 1
data1 = [["Mango", "Calamansi"], ["Mango", "Calamansi", "Saba"], ["Calamansi", "Saba"], ["Mango", "Saba"]]
print("\nExample 1: Summer Fruit Stand")
for itemset, support in get_freq(data1, 0.5):
    print(f"Frequent Items: {list(itemset)} | Support: {support*100}%")

# Example 2
data2 = [["Green Mango", "Bagoong"], ["Green Mango", "Salt"], ["Green Mango", "Bagoong", "Chili"], ["Bagoong", "Chili"]]
print("\nExample 2: Specialized Pairings")
for itemset, support in get_freq(data2, 0.5):
    print(f"Frequent Items: {list(itemset)} | Support: {support*100}%")