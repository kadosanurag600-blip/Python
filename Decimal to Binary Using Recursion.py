def dec_to_bin(n):
    if n > 1:
        dec_to_bin(n // 2)
    print(n % 2, end="")

num = int(input("Enter decimal number: "))
dec_to_bin(num)