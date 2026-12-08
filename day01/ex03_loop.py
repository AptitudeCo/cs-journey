"""Exercise 3 — a loop and a running total."""
total = 0
for i in range(1, 11):
    total += i
    if i % 5 == 0:
        print(f"after {i}: total = {total}")
print("final:", total)

# TODO: compute the same total with a while loop instead

while_loop_total = 0

while_loop_i = 1
while while_loop_i <= 10:
    while_loop_total += while_loop_i
    if while_loop_i % 5 == 0:
        print(f"after {while_loop_i}: total = {while_loop_total}")
    while_loop_i += 1
print("final:", while_loop_total)
