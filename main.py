"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt and prints it.

Chosen line (158/200 chars) — pairwise winner of three candidates against the
judge brief (a one-liner about being lazy, the laugh lands on a twist, fresh,
tight wording, a likably lazy voice):
  "My fitness tracker congratulated me on 10,000 steps yesterday, then
   realised I'd just been pacing to the fridge and back 214 times while
   deciding what to eat."
Why it won: the twist is specific and fresh (a tracker congratulating fridge
pacing, 214 times) and the kicker — pacing while only *deciding* what to eat
— is a second turn in the same line. The runners-up lost on a familiar joke
(a pile called a storage solution) and on a short line with no number and no
second turn (the standing desk).
"""
import os

LINE = ("My fitness tracker congratulated me on 10,000 steps yesterday, then "
        "realised I'd just been pacing to the fridge and back 214 times "
        "while deciding what to eat.")
MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read it back: the graded artifact must be exactly the line. A program
    # that prints the line but leaves no file (or a different file) scores
    # nothing, so fail loudly here instead of silently shipping an empty run.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
