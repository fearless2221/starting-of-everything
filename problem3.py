problems = [0, -1, 4, -3, 2, -5]

zero_lst = []
under_zero = []
on_zero = []

def move_numbers():
    for problem in problems:
        if problem == 0:
            zero_lst.append(problem)
        elif problem > 0:
            on_zero.append(problem)
        else:
            under_zero.append(problem)
        
    return zero_lst+on_zero+under_zero

print(move_numbers())