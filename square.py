def square_list():
    lst = [2, 19, 47, 88]
    odd_numbers = []
    even_numbers = []

    for num in lst:
        square = num ** 2
        print(f"{num} squared is {square}")
        if square % 2 == 0:
            even_numbers.append(square)
        else:
            odd_numbers.append(square)
    
    print("Even squares:", even_numbers)
    print("Odd squares:", odd_numbers)
square_list()