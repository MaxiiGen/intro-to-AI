import random, string

def evolve(target):
    chars = string.ascii_letters + " "
    pop = [''.join(random.choice(chars) for _ in range(len(target))) for _ in range(100)]
    
    for gen in range(1, 1001):
        pop = sorted(pop, key=lambda x: sum(1 for a, b in zip(x, target) if a == b), reverse=True)
        if pop[0] == target: return pop[0], gen
        
        next_gen = pop[:10]
        while len(next_gen) < 100:
            p1, p2 = random.sample(next_gen, 2)
            child = ''.join(c if random.random() > 0.1 else random.choice(chars) 
                           for c in (p1[:len(target)//2] + p2[len(target)//2:]))
            next_gen.append(child)
        pop = next_gen
    return pop[0], 1000

print("EVOLUTIONARY ALGORITHM: FRUIT DNA")
print("=" * 45)

# Example 1
res1, gen1 = evolve("Lanzones")
print(f"\nExample 1: Evolving 'Lanzones'")
print(f"Result: {res1} | Success at Generation: {gen1}")

# Example 2
res2, gen2 = evolve("Guyabano")
print(f"\nExample 2: Evolving 'Guyabano'")
print(f"Result: {res2} | Success at Generation: {gen2}")