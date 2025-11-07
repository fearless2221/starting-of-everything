import json
with open("sales.json", encoding="utf-8") as f:
    infos = json.load(f)
infos = infos['sales']

def beckend_side():
    total = []
    new_lst = []
    new_dict = {}
    for info in infos:
        name = info['product']
        price = info['price']
        quantity = info['quantity']
        total.append(price*quantity)
        new_dict[name] = new_dict.get(name,0)+price*quantity
    summa = sum(total)
        
    
    for name,price in new_dict.items():
        new_lst.append([price,name])
        print(f"-{name} {price}")
    new_lst = sorted(new_lst)
        
    print(f"eng ko'p daromad keltirgan maxsulot {new_lst[-1][1]} ({new_lst[-1][0]})")
    print(f"umumiy tushum {summa} so'm")
beckend_side()
