import numpy as np
import pandas as pd

print("Welcome to the House Price prediction tool!")
data = {"size": [1000, 1500, 2000, 2500], "price": [2000000, 2050000, 2100000, 2150000] }
df = pd.DataFrame(data)
print("Sample Data")
print(df)

# Finding mean of sample_price and sample_size of houses
mean_x = df["size"].mean()
mean_y = df["price"].mean()

# Finding slope(m)
num = ((df["size"]-mean_x)*(df["price"]-mean_y)).sum()
denom = ((df["size"]-mean_x)**2).sum()
m = num/denom
print(f"\nSlope(m) = {m}")
c = mean_y - (m*mean_x)
print(f"Intercept(c) = {c}")

while True:
    print('''
Choose the options to continue
1. Check the price of your house.
2. Exit''')
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            input_size = int(input("Enter the size of your House (sq. ft.): "))
            def price_predictor(size):
                p = (m*size) + c
                return p

            print(f"Price for {input_size} sq. ft. is ₹{price_predictor(input_size)}")
        
        case 2:
            break

        case _:
            print("Invalid Choice. Please enter a valid choice....")
print("ThankYou for using house price predictor tool!")