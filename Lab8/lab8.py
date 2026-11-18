# import sys
# import matplotlib.pyplot as plt

# S = "cggactgatctatctaaaaaaaaaaaaaaaaaaaaaaaaaaacgtagcatctatcgatctatctagcgatcta"

# WINDOW = 30
# STEP = 1


# def cg_percent(seq):
#     seq = seq.upper()
#     a, c, g, t = (seq.count(n) for n in "ACGT")
#     total = a + c + g + t
#     return 100.0 * (c + g) / total if total else 0.0


# def kappa_ic(seq):
#     seq = seq.upper()
#     n = len(seq)
#     if n < 2:
#         return 0.0
#     total = 0.0
#     for u in range(1, n):
#         shifted = seq[u:]
#         matches = sum(1 for i in range(len(shifted)) if seq[i] == shifted[i])
#         total += matches / len(shifted) * 100
#     return round(total / (n - 1), 2)


# def sliding_windows(seq, window=WINDOW, step=STEP):
#     for i in range(0, len(seq) - window + 1, step):
#         yield i, seq[i:i + window]


# def dna_pattern(seq, window=WINDOW, step=STEP):
#     cg_values, ic_values = [], []
#     for _, w in sliding_windows(seq, window, step):
#         cg_values.append(round(cg_percent(w), 2))
#         ic_values.append(kappa_ic(w))
#     return cg_values, ic_values


# def center_of_weight(cg_values, ic_values):
#     n = len(cg_values)
#     return sum(cg_values) / n, sum(ic_values) / n


# def read_fasta(path):
#     with open(path) as f:
#         return "".join(line.strip() for line in f if not line.startswith(">"))


# def plot_pattern(cg_values, ic_values, title, out_file):
#     cx, cy = center_of_weight(cg_values, ic_values)

#     fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

#     ax1.scatter(cg_values, ic_values, s=18, c="tab:blue", alpha=0.7, label="windows")
#     ax1.scatter([cx], [cy], s=120, c="tab:red", marker="o",
#                 edgecolors="black", label=f"center ({cx:.2f}, {cy:.2f})")
#     ax1.set_xlabel("C+G %")
#     ax1.set_ylabel("Kappa IC")
#     ax1.set_title(f"DNA pattern - {title}")
#     ax1.grid(alpha=0.3)
#     ax1.legend()

#     pos = range(1, len(cg_values) + 1)
#     ax2.plot(pos, cg_values, label="C+G %", color="tab:green")
#     ax2.plot(pos, ic_values, label="Kappa IC", color="tab:purple")
#     ax2.set_xlabel("window start position")
#     ax2.set_ylabel("value")
#     ax2.set_title("C+G % and IC along the sequence")
#     ax2.grid(alpha=0.3)
#     ax2.legend()

#     fig.tight_layout()
#     fig.savefig(out_file, dpi=120)
#     print(f"Plot saved to {out_file}")
#     plt.show()


# def main():
#     if len(sys.argv) > 1:
#         seq = read_fasta(sys.argv[1])
#         window = int(sys.argv[2]) if len(sys.argv) > 2 else WINDOW
#         title = sys.argv[1]
#     else:
#         seq, window, title = S, WINDOW, "test sequence S"

#     print(f"Sequence length: {len(seq)}")
#     print(f"Whole sequence  C+G% = {cg_percent(seq):.2f}")
#     print(f"Whole sequence  IC   = {kappa_ic(seq):.2f}")

#     cg_values, ic_values = dna_pattern(seq, window)
#     print(f"\nWindow = {window}, step = {STEP}, windows = {len(cg_values)}")
#     print(f"{'pos':>4} {'C+G%':>7} {'IC':>7}")
#     for i, (cg, ic) in enumerate(zip(cg_values, ic_values), start=1):
#         print(f"{i:>4} {cg:>7.2f} {ic:>7.2f}")

#     cx, cy = center_of_weight(cg_values, ic_values)
#     print(f"\nCenter of weight: C+G% = {cx:.2f}, IC = {cy:.2f}")

#     plot_pattern(cg_values, ic_values, title, "dna_pattern.png")


# if __name__ == "__main__":
#     main()


S1 = "0111000010101011"
S2 = "1101001100110010"

MATCH = 10
MISMATCH = -5
GAP = -7

n, m = len(S1), len(S2)
H = [[0] * (m + 1) for _ in range(n + 1)]

best, best_pos = 0, (0, 0)
for i in range(1, n + 1):
    for j in range(1, m + 1):
        diag = H[i - 1][j - 1] + (MATCH if S1[i - 1] == S2[j - 1] else MISMATCH)
        up = H[i - 1][j] + GAP
        left = H[i][j - 1] + GAP
        H[i][j] = max(0, diag, up, left)
        if H[i][j] > best:
            best, best_pos = H[i][j], (i, j)

print("     " + "".join(f"{c:>4}" for c in " " + S2))
for i in range(n + 1):
    label = S1[i - 1] if i > 0 else " "
    print(f"{label:>4} " + "".join(f"{v:>4}" for v in H[i]))

a1, a2 = [], []
i, j = best_pos
while i > 0 and j > 0 and H[i][j] > 0:
    score = H[i][j]
    if score == H[i - 1][j - 1] + (MATCH if S1[i - 1] == S2[j - 1] else MISMATCH):
        a1.append(S1[i - 1]); a2.append(S2[j - 1]); i -= 1; j -= 1
    elif score == H[i - 1][j] + GAP:
        a1.append(S1[i - 1]); a2.append("-"); i -= 1
    else:
        a1.append("-"); a2.append(S2[j - 1]); j -= 1

a1, a2 = "".join(reversed(a1)), "".join(reversed(a2))
bars = "".join("|" if x == y else (" " if "-" in (x, y) else ".") for x, y in zip(a1, a2))

print(f"\nBest score: {best} at cell {best_pos}")
print(f"S1[{i + 1}..{best_pos[0]}]  {a1}")
print(f"{'':{len(f'S1[{i + 1}..{best_pos[0]}]')}}  {bars}")
print(f"S2[{j + 1}..{best_pos[1]}]  {a2}")