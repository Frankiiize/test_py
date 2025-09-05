def digitize(n = 0):
    str = f"{n}"

    number_list = []

    for num in str:
        number_list.append(int(num))
        pass
    number_list.reverse()
    return number_list


print(digitize())