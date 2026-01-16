"""
Constructive strategy for the circular coin flipping puzzle with random rotations.

Model
-----
- n coins in a circle, state as a binary list of length n (1=heads, 0=tails).
- Each move: choose a consecutive block of length k and flip all k coins.
- After each move, the circle is rotated by an adversary (unknown shift).
- Goal: reach all-0 or all-1.

Theory
------
It is possible for all starting states and all rotation sequences within a bounded
number of moves if and only if gcd(n, k) = 1. The constructive algorithm below
follows the polynomial method over GF(2):
  f(x) = 1 + x + ... + x^{k-1}
  m(x) = x^n + 1  (since over GF(2), x^n - 1 = x^n + 1)
Find a(x), b(x) such that a(x) f(x) + b(x) m(x) = g(x) where g(x) is either 1 or x+1.
Then a(x) f(x) == g(x) (mod m(x)). From coefficients of a(x) reduced mod n we get
the sequence of length-k block flips that realizes g(x) in the quotient ring.

We then implement rotation-robust execution by re-canonicalizing the observed
ring before each sub-flip (lexicographically minimal rotation) and mapping the
intended start index t in the canonical frame to the current observed frame.

Public API
----------
- compute_strategy(n, k): returns a dictionary with fields including:
    - ok: bool, True if gcd(n,k)=1 and strategy exists
    - g: 1 or 3 (binary for polynomial 1 or x+1)
    - T: sorted list of start indices (0..n-1) for the macro that realizes g(x)
    - flip_macro(state, offset): function that applies the macro realizing g(x)
      at a given offset (offset shifts T by that amount modulo n) with
      rotation-robust execution (requires an adversary rotation callback).
- unify_state(state, adversary_rotate): performs the bounded sequence of macros
  to make all coins equal (all 0 or all 1) depending on the parity case.

This module avoids external dependencies and uses Python integers to represent
GF(2) polynomials for algebraic steps.
"""

from __future__ import annotations

from typing import Callable, List, Tuple, Dict


# -------------- GF(2) polynomial arithmetic using Python integers --------------

def poly_deg(p: int) -> int:
    """Degree of polynomial p over GF(2). deg(0) = -1 by convention."""
    if p == 0:
        return -1
    return p.bit_length() - 1


def poly_add(a: int, b: int) -> int:
    """Addition over GF(2): XOR."""
    return a ^ b


def poly_mul(a: int, b: int) -> int:
    """Multiply polynomials over GF(2) without reduction."""
    res = 0
    x = a
    y = b
    while y:
        if y & 1:
            res ^= x
        y >>= 1
        x <<= 1
    return res


def poly_divmod(a: int, b: int) -> Tuple[int, int]:
    """Divide a by b over GF(2) (with b != 0). Returns (q, r) such that a = q*b + r."""
    if b == 0:
        raise ZeroDivisionError("Polynomial division by zero")
    da = poly_deg(a)
    db = poly_deg(b)
    if da < db:
        return 0, a
    q = 0
    r = a
    shift = da - db
    bb = b << shift
    for s in range(shift, -1, -1):
        if r & (1 << (db + s)):
            q ^= 1 << s
            r ^= bb
        bb >>= 1
    return q, r


def poly_gcdext(a: int, b: int) -> Tuple[int, int, int]:
    """Extended GCD for polynomials over GF(2).
    Returns (g, x, y) such that x*a + y*b = g where g = gcd(a, b).
    """
    # Initialize
    old_r, r = a, b
    old_s, s = 1, 0  # coefficients for a
    old_t, t = 0, 1  # coefficients for b
    while r:
        q, _ = poly_divmod(old_r, r)
        # (old_r, r) = (r, old_r - q*r)
        tmp = r
        r = poly_add(old_r, poly_mul(q, r))
        old_r = tmp
        # (old_s, s) = (s, old_s - q*s)
        tmp = s
        s = poly_add(old_s, poly_mul(q, s))
        old_s = tmp
        # (old_t, t) = (t, old_t - q*t)
        tmp = t
        t = poly_add(old_t, poly_mul(q, t))
        old_t = tmp
    # At this point, old_r is gcd, and old_s*a + old_t*b = old_r
    return old_r, old_s, old_t


def reduce_mod_xn1(p: int, n: int) -> int:
    """Reduce polynomial p modulo x^n + 1 over GF(2), i.e., fold coefficients by period n.
    Since x^n == 1 in the quotient GF(2)[x]/(x^n + 1), we reduce by mapping degree d to d % n.
    """
    if p == 0:
        return 0
    res_bits = [0] * n
    d = p
    idx = 0
    while d:
        if d & 1:
            res_bits[idx % n] ^= 1
        idx += 1
        d >>= 1
    # Reconstruct integer
    res = 0
    for i in range(n - 1, -1, -1):
        res = (res << 1) | (res_bits[i] & 1)
    return res


def bits_positions(p: int) -> List[int]:
    """Return positions i where bit i of p is 1 (from LSB as x^0)."""
    res = []
    i = 0
    while p:
        if p & 1:
            res.append(i)
        p >>= 1
        i += 1
    return res


# -------------- Rotation-robust state operations --------------

def rotate(state: List[int], shift: int) -> List[int]:
    n = len(state)
    shift %= n
    if shift == 0:
        return state[:]
    return state[-shift:] + state[:-shift]


def minimal_rotation_shift(state: List[int]) -> int:
    """Booth's algorithm to find the starting index of the lexicographically minimal rotation."""
    s = state
    n = len(s)
    i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        a = s[(i + k) % n]
        b = s[(j + k) % n]
        if a == b:
            k += 1
            continue
        if a > b:  # since 0 < 1 in lexicographic order
            i += k + 1
            if i <= j:
                i = j + 1
        else:
            j += k + 1
            if j <= i:
                j = i + 1
        k = 0
    start = min(i, j)
    return start % n


def flip_window(state: List[int], start: int, k: int) -> None:
    """Flip k consecutive coins in-place starting at index start (mod n)."""
    n = len(state)
    for t in range(k):
        idx = (start + t) % n
        state[idx] ^= 1


# -------------- Strategy construction --------------

class RotationAdversary:
    """Adversary that rotates the state after each atomic flip.
    Provide a callable rotate(state) that mutates or returns rotation shift.
    For simplicity here, adversary is a function: adversary_rotate(state) -> int shift
    """

    def __init__(self, rotate_fn: Callable[[List[int]], int] | None = None):
        self.rotate_fn = rotate_fn

    def apply(self, state: List[int]) -> None:
        if self.rotate_fn is None:
            return
        shift = self.rotate_fn(state)
        if isinstance(shift, int) and shift:
            new_state = rotate(state, shift)
            state[:] = new_state


def compute_strategy(n: int, k: int) -> Dict:
    """Compute the constructive strategy ingredients for given n, k.
    Returns a dict with keys:
      ok: bool
      reason: str if not ok
      g: int (1 for polynomial 1, or 3 for x+1)
      T: List[int] positions in 0..n-1 for macro realizing g(x)
    """
    if n <= 0 or k <= 0 or k > n:
        return {"ok": False, "reason": "invalid n or k"}
    # Quick necessary condition
    from math import gcd
    if gcd(n, k) != 1:
        return {"ok": False, "reason": "gcd(n, k) != 1; no universal bounded strategy"}

    # Build polynomials
    f = (1 << k) - 1  # 1 + x + ... + x^{k-1}
    m = (1 << n) | 1  # x^n + 1 over GF(2)

    g, a, _b = poly_gcdext(f, m)
    # Reduce a modulo x^n + 1 (fold by period n)
    a_mod = reduce_mod_xn1(a, n)

    # Two acceptable gcd cases: 1 or x+1 (binary 0b11)
    if g == 1:
        goal = 1  # delta
    elif g == 0b11:
        goal = 0b11  # x + 1 (adjacent pair)
    else:
        # In principle with gcd(n,k)=1 this shouldn't happen; guard anyway
        return {
            "ok": False,
            "reason": f"unexpected gcd polynomial {g:b}; strategy requires gcd=1 or x+1",
        }

    # a(x) f(x) == goal (mod x^n+1), so bits of a_mod indicate start indices for the macro
    T = sorted(bits_positions(a_mod))
    return {"ok": True, "g": goal, "T": T, "n": n, "k": k}


def make_flip_macro(n: int, k: int, T: List[int]) -> Callable[[List[int], int, RotationAdversary], None]:
    """Build the rotation-robust macro that realizes g(x) at a given offset.
    The macro applies, for each t in T (shifted by offset), one atomic flip of k
    consecutive coins, re-canonicalizing the state before every atomic flip.
    """

    def macro(state: List[int], offset: int, adversary: RotationAdversary) -> None:
        for t in T:
            # Re-canonicalize to lexicographically minimal rotation
            s = minimal_rotation_shift(state)
            # In canonical frame canon = rotate(state, s), index i maps to (i - s) mod n in current frame
            start = (t + offset - s) % n
            flip_window(state, start, k)
            # Apply adversary rotation after each atomic flip
            adversary.apply(state)

    return macro


def unify_state(
    state: List[int],
    adversary: RotationAdversary,
    n: int,
    k: int,
    g: int,
    T: List[int],
) -> Tuple[List[int], int]:
    """Turn the ring into all-equal using the computed macro.
    Returns (final_state, macro_calls) where macro_calls is number of macro invocations.
    """
    macro = make_flip_macro(n, k, T)

    def all_equal(s: List[int]) -> bool:
        return all(x == s[0] for x in s)

    calls = 0

    if g == 1:
        # We can flip a single coin at any desired offset.
        # Choose target as majority bit to minimize flips.
        ones = sum(state)
        target = 1 if ones >= (n - ones) else 0
        # Iterate through positions in canonical order and fix mismatches.
        # Use re-canonicalization at each step to locate intended index.
        for i in range(n):
            s = minimal_rotation_shift(state)
            canon = rotate(state, s)
            if canon[i] != target:
                # flip single at offset i: macro with offset i
                macro(state, i, adversary)
                calls += 1
            if all_equal(state):
                break
    elif g == 0b11:
        # Only adjacent-pair toggle available. Parity is invariant.
        # For gcd(n,k)=1 with k even, n must be odd. Choose target by parity.
        parity = sum(state) & 1
        target = 1 if parity == (n & 1) else 0  # if odd parity and n odd -> target all-1
        # Sweep to propagate mismatches forward.
        # Use an O(n^2) cap to ensure convergence under adversarial rotations.
        max_steps = 10 * n * n
        steps = 0
        while steps < max_steps:
            s = minimal_rotation_shift(state)
            canon = rotate(state, s)
            if all(x == target for x in canon):
                break
            # Find first index where bit != target and toggle pair at that index
            idx = next((i for i, v in enumerate(canon) if v != target), None)
            if idx is None:
                break
            macro(state, idx, adversary)
            calls += 1
            steps += 1
    else:
        raise ValueError("Unsupported g; expected 1 or x+1")

    return state, calls


__all__ = [
    "compute_strategy",
    "make_flip_macro",
    "unify_state",
    "RotationAdversary",
    "minimal_rotation_shift",
    "rotate",
]
