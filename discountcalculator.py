def calculate_discount(price, discount_percent):

    """Calculates the final price after applying a discount.
    Applies discount only if discount_percent is 20% or higher."""
    
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

        if __name__ == "__main__":
            try:
                price = float(input("Enter the original price of the item: "))
                discount_percent = float(input("Enter the discount percentage: "))
                if price < 0 or discount_percent < 0:
                    print("Error: Price and discount percentage must be non-negative values.")
                else:
                    final_price = calculate_discount(price, discount_percent)
                    if discount_percent >= 20:
                        print(f"Final price after {discount_percent}% discount is: ${final_price:.2f}")
                    else:
                        print(f"No discount applied. Original price is: ${price:.2f}")
            except ValueError:
                print("Invalid input! Please enter numeric values for price and discount percent.")