def users_input():
    choice = input("sanani (12.04.2021) kurinishida kiriting ")
    return choice

def show_months():
   return  {
        "01": "Yanvar", "02":"Fevral", "03":"Mart", "04": "Aprel",
        "05": "May", "06": "Iyun", "07": "Iyul", "08": "Avgust",
        "09": "Sentyabr", "10": "Oktyabr", "11": "Noyabr", "12": "Dekabr"
    }
def beckend():
    choice = users_input()
    months = show_months()
    day,month,year = choice.split(".")
    direct_data = months.get(month,"Nomalum oy")
    day = str(int(day))
    return (f"{day} {direct_data} {year} yil")
print(beckend())