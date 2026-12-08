"""Exercise 4 — Guttag ch. 1 finger exercises (the reading block, 45-55 min).

Read: Guttag_ch1_getting_started.pdf (pages 1-9 of the PDF, = book chapter 1)
Then implement the two finger exercises below WITHOUT copying from the book.
"""


# ------------------------------------------------------------------
# Finger exercise 1 (p.1 of the book): square root by exhaustive search
# "Start with a guess g. If g*g is close enough to x, stop. Otherwise create
#  a new guess by averaging g and x/g."
# Write it as a function. Return the guess.
# ------------------------------------------------------------------
def sqrt_guess(x, tolerance=0.0001):
    g = x / 2.0
    # TODO 1: loop until |g*g - x| < tolerance, then return g
    return g


# ------------------------------------------------------------------
# Finger exercise 2 (p.4 of the book): an algorithm for driving between
# two destinations, written so literally that a computer would obey it.
# Write the human version first as a numbered list in a comment, then the
# code.
# ------------------------------------------------------------------
# TODO 2: your algorithm here, as a comment
#
# TODO 3: then implement it as a function that takes a list of steps
#         (e.g. a list of strings) and prints them one per line.


if __name__ == "__main__":
    for n in (4, 9, 16, 25):
        g = sqrt_guess(n)
        print(f"sqrt({n}) = {g:.4f}   (g*g = {g * g:.4f})")
