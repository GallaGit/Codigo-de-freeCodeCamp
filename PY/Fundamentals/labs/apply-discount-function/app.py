price = 1000.67
discount = 35
final_price = price - (price * discount / 100)

def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return "The price should be a number"

    elif not isinstance(discount, (int, float)):
        return "The discount should be a number"

    elif price <= 0:
        return "The price should be greater than 0"

    elif discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"

    else:
        discount_amount = price * discount / 100
        final_price = price - discount_amount
        return final_price

print(f"The final price is {final_price:.2f} dollars")