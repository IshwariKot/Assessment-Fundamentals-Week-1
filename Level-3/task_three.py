"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    Invoice = "VAT RECEIPT\n\n"
    original_total = 0
    VAT_total = 0
    lines = receipt_string.splitlines()
    for line in lines:
        VAT_price = float(line[-4:])
        original_price = VAT_price*0.8

        if line[0:5] == "Total":
            original_total = original_price
            VAT_total = VAT_price - original_price

        else:
            Invoice = Invoice + line[0:-4]
            Invoice = Invoice + str(format(original_price, '.2f')) + "\n"

    if len(lines) > 1:
        Invoice = Invoice + "\n"

    inc_VAT = format(original_total + VAT_total, '.2f')
    original_total = format(original_total, '.2f')
    VAT_total = format(VAT_total, '.2f')
    Invoice = Invoice + "Total: £" + \
        str(original_total,) + "\nVAT: £" + str(VAT_total) + \
        "\nTotal inc VAT: £" + str(inc_VAT)
    return Invoice


# def generate


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
