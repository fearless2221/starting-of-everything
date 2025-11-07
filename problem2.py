def show_students():

    data = [
    ("user1", 50),
    ("user2", 60),
    ("user1", 40),
    ("user3", 30)
]
    return data


new_dict = {}
def beckend():
    new_lst = []
    infos =show_students()
    for name,grade in infos:
        new_dict[name] = new_dict.get(name,0)+grade
    for name,total in new_dict.items():
        new_lst.append([total,name])
    new_lst = sorted(new_lst)
    print(new_lst[-1][1])

beckend()