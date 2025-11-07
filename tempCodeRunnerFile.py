import json
with open("sales.json", encoding="utf-8") as f:
    infos = json.load(f)
infos = infos['sales']

def beckend_side():
    new_lst = []
    new_dict = {}
    for info in infos:
        name = info['product']
        price = info['price']
        quantity = info['quantity']
        new_dict[name] = new_dict.get(name,0)+price*quantity
    
    for name,price in new_dict.items():
        new_lst.append((price,name))
        print(new_lst)
        print(f"-{name} {price}")
    print(max(new_dict))
beckend_side()
