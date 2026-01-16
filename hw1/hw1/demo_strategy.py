import random
from typing import List

from coin_strategy import compute_strategy, RotationAdversary, unify_state, rotate


def adversary_random(max_shift: int):
    def _fn(state: List[int]) -> int:
        return random.randint(0, max_shift)
    return _fn


def run_demo(n: int, k: int, trials: int = 5, seed: int = 0) -> None:
    random.seed(seed)
    info = compute_strategy(n, k)
    if not info.get("ok"):
        print(f"n={n}, k={k}: {info.get('reason')}")
        return
    g = info["g"]
    T = info["T"]
    print(f"n={n}, k={k} -> strategy ok, g={'1' if g==1 else 'x+1'}, |T|={len(T)}, T={T}")

    for t in range(trials):
        state = [random.randint(0, 1) for _ in range(n)]
        adv = RotationAdversary(adversary_random(n - 1))
        final, calls = unify_state(state, adv, n, k, g, T)
        ok = all(x == final[0] for x in final)
        print(f"  trial {t+1}: calls={calls}, success={ok}, final={final}")


if __name__ == "__main__":
    # Example runs
    run_demo(5, 2, trials=3, seed=42)
    run_demo(7, 4, trials=3, seed=7)
    run_demo(6, 2, trials=2, seed=1)  # expect impossible
