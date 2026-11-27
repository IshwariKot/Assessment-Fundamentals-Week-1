"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []

#####
#
# COPY YOUR CODE FROM LEVEL 1 BELOW
#
#####


def add_to_basket(item: dict) -> list:
    basket.append(item)
    return basket


def generate_receipt(basket: list) -> str:
    if len(basket) == 0:
        return "Basket is empty"

    Total = 0.0
    Receipt = ""
    item_count = basket_count(basket)
    for item, count in item_count.items():
        name = item[0]
        price = item[1]
        item_total = price*count

        Total = Total + item_total

        if price == 0:
            Receipt = Receipt + name + " x " + str(count) + " - Free"
        else:
            Receipt = Receipt + name + " x " + \
                str(count) + " - £" + str(format(item_total, '.2f')+"\n")

    Receipt += "Total: £" + str(format((Total), '.2f'))
    return Receipt


def basket_count(basket: list) -> dict:
    """This function will take in basket as a list 
    containing dictionaries of each each item's name and price. It will return a 
    dictionary with the key being name and price as a tuple, and the count being the value"""
    Items = []
    item_count = {}
    for each in basket:
        Items.append((each['name'], each["price"]))
    for item in Items:
        counter = Items.count(item)
        item_count[item] = counter
    return item_count

#####
#
# COPY YOUR CODE FROM LEVEL 1 ABOVE
#
#####


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
