import random
from typing import List, Tuple


def apply_flip_window(state: List[int], start: int, k: int) -> None:
    n = len(state)
    for t in range(k):
        state[(start + t) % n] ^= 1


def rotate(state: List[int], r: int) -> None:
    n = len(state)
    r %= n
    if r:
        new_state = state[-r:] + state[:-r]
        state[:] = new_state


def adversary_pair_cancel(n: int, seq: List[int]) -> List[int]:
    """
    Given a nominal starting index sequence 'seq' of length L, the adversary
    chooses per-step rotations so that the realized indices become:
      - if L even: t1=t2, t3=t4, ... (pairs cancel),
      - if L odd:  t1=t2, t3=t4, ..., leaving only the last tL effective.
    We return the realized index sequence (t1,...,tL) modulo n.
    """
    L = len(seq)
    realized = []
    # We construct arbitrary targets matching the pattern and back-solve rotations.
    # Since the controller can't observe, only the realized sequence matters.
    i = 0
    while i + 1 < L:
        t = random.randrange(n)
        realized.append(t)
        realized.append(t)  # pair to cancel
        i += 2
    if i < L:
        realized.append(random.randrange(n))  # last single
    return [x % n for x in realized]


def simulate_blind(n: int, k: int, L: int, trials: int = 5, seed: int = 0) -> None:
    random.seed(seed)
    print(f"Blind strategy demo: n={n}, k={k}, sequence length L={L}")
    for t in range(trials):
        # Random nominal plan and random initial state
        nominal_seq = [random.randrange(n) for _ in range(L)]
        state = [random.randrange(2) for _ in range(n)]
        init = state[:]
        realized = adversary_pair_cancel(n, nominal_seq)

        # Apply realized flips (adversary rotations are abstracted away)
        for idx in realized:
            apply_flip_window(state, idx, k)

        all_equal = all(x == state[0] for x in state)
        effect = "identity" if state == init else ("single-window" if L % 2 == 1 and sum(a ^ b for a, b in zip(state, init)) == k else "other")
        print(f"  trial {t+1}: all_equal={all_equal}, effect={effect}, init={init}, final={state}")


if __name__ == "__main__":
    # Show that any fixed finite L can be neutralized by adversary
    for L in (2, 4, 6):
        simulate_blind(n=7, k=3, L=L, trials=3, seed=42 + L)
    for L in (1, 3, 5):
        simulate_blind(n=7, k=3, L=L, trials=3, seed=99 + L)
