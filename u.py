import itertools

# Players: 0:Antoine, 1:Bella, 2:Cheryl, 3:Dave, 4:Ed, 5:Faye, 6:Gemma
fav_len = [6, 10, 7, 5, 12, 7, 7]
primes = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
squares = {4, 9, 16}
fibs = {0, 1, 2, 3, 5, 8}
abundants = {12, 18, 20, 24}
primorials = {2, 6, 30}
# Note: in puzzle hunts, "unlucky number" is usually 13 (or 4, or the sequence 1, 3, 7, 9, 13, 15...)
unlucky = {13}  # Change to {1, 3, 7, 9, 13, 15, 21} if using Ulam's "lucky numbers" / unlucky complement

valid_silvers = []
for S in itertools.product(range(9), repeat=7):
    if S[1] not in fibs: continue
    if S[1] + S[2] + S[0] != 6: continue
    if sum(s % 2 == 1 for s in S) > 1: continue
    non_zero = [s for s in S if s > 0]
    counts = [non_zero.count(x) for x in set(non_zero)]
    if sorted(counts) != [1] * (len(counts) - 1) + [2]: continue
    if not (S[0] == 0 or S[2] == 0 or S[6] == 0): continue
    if S[4] == 0 or S[6] == 0: continue
    valid_silvers.append(S)

print(f"Valid silver tuples: {len(valid_silvers)}")

names = ["Antoine", "Bella", "Cheryl", "Dave", "Ed", "Faye", "Gemma"]
solutions = 0

for S in valid_silvers:
    # 1. Pick k (positive integer) that divides both S[4] (Ed) and S[6] (Gemma)
    for k in range(1, 9):
        if S[4] % k != 0 or S[6] % k != 0: continue
        g_ed = S[4] // k
        g_gemma = S[6] // k
        if not (1 <= g_ed <= 8 and 1 <= g_gemma <= 8): continue

        # 2. Pick Antoine (0) and Cheryl (2) such that G[0]+G[2]+G[6] is abundant
        for g_ant in range(9):
            if g_ant + S[0] <= 1: continue
            # Antoine = Bella + 1 -> Bella's total is fixed!
            t_bella = (g_ant + S[0]) - 1
            g_bella = t_bella - S[1]
            if not (0 <= g_bella <= 8 and t_bella > 1): continue

            for g_cher in range(9):
                if g_cher + S[2] <= 1: continue
                if (g_ant + g_cher + g_gemma) not in abundants: continue

                # 3. Only Dave (3) and Faye (5) left!
                for g_dave in range(9):
                    t_dave = g_dave + S[3]
                    if t_dave not in primes: continue
                    # Tomb difference: Dave (3) and Ed (4)
                    if abs((g_dave + g_ed) - (S[3] + S[4])) != 1: continue

                    for g_faye in range(9):
                        t_faye = g_faye + S[5]
                        if t_faye <= 1: continue
                        if (t_faye + (g_cher + S[2])) not in primes: continue
                        if (t_faye + (g_gemma + S[6])) not in unlucky: continue

                        G = [g_ant, g_bella, g_cher, g_dave, g_ed, g_faye, g_gemma]
                        T = [G[i] + S[i] for i in range(7)]

                        if sum(t in squares for t in T) != 4: continue
                        if sum(t % 2 == 1 for t in T) < 3: continue
                        if sum(g in primes for g in G) != 4: continue
                        if not any(abs(G[i] - S[i]) == 3 for i in range(7)): continue
                        if not (2 <= sum(S[i] > G[i] for i in range(7)) <= 3): continue
                        if sum(T) % 2 != 0: continue
                        if (T[4] + T[3] + T[5] + T[2]) < (T[0] + T[1] + T[6]): continue
                        if sum(t >= 10 for t in T) != 1: continue
                        if abs(sum(G) - sum(S)) not in primorials: continue
                        if not any(T[i] == fav_len[i] and S[i] == 0 for i in range(7)): continue

                        # Exact 3rd person with S/G == k
                        others = [i for i in range(7) if i not in (4, 6) and G[i] > 0 and S[i] % G[i] == 0 and S[i] // G[i] == k]
                        if len(others) != 1: continue

                        solutions += 1
                        print(f"=== Solution #{solutions} (k={k}) ===")
                        for i in range(7):
                            print(f"{names[i]:8s} | Gold: {G[i]} | Silver: {S[i]} | Total: {T[i]}")

print(f"Done. Total solutions: {solutions}")