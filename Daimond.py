n = 5

# Upper pyramid
for i in range(n):
    for j in range(n - i - 1):
        print("  ", end="")
    for j in range(2 * i + 1):
        print("* ", end="")
    print()

# Lower inverted pyramid (starts at 1 to avoid duplicating the middle row)
for i in range(0, n):
    for j in range(i):
        print("  ", end="")
    for j in range((2 * n - 1) - 2 * i):
        print("* ", end="")
    print()