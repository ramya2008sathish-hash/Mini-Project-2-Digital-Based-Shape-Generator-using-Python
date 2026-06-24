shape = input("Enter shape (square, rectangle, triangle, pyramid, circle): ")

n = 3   # size

if shape == "square":
    for i in range(n):
        print("* " * n)

elif shape == "rectangle":
    for i in range(n):
        print("* " * (n + 3))

elif shape == "triangle":
    for i in range(1, n + 1):
        print("* " * i)

elif shape == "pyramid":
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)

elif shape == "circle":
    r = 5
    for i in range(-r, r + 1):
        for j in range(-r, r + 1):
            if i*i + j*j <= r*r:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

else:
    print("Invalid shape name!")
