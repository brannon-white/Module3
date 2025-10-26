def main():
    try:
        food_charge = float(input("Enter the charge for the food: $"))
        
        tip_rate = 0.18  
        tax_rate = 0.07  
        
        tip_amount = food_charge * tip_rate
        tax_amount = food_charge * tax_rate
        
        total_price = food_charge + tip_amount + tax_amount
        
        print("\n" + "="*40)
        print("MEAL COST BREAKDOWN")
        print("="*40)
        print(f"Food charge:      ${food_charge:.2f}")
        print(f"Tip (18%):        ${tip_amount:.2f}")
        print(f"Sales tax (7%):   ${tax_amount:.2f}")
        print("-" * 40)
        print(f"Total amount:     ${total_price:.2f}")
        print("="*40)
        
    except ValueError:
        print("Error: Please enter a valid number for the food charge.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()