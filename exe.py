sales_w1 = [7,3,42,19,15,35,9]
sales_w2 = [12,4,26,10,7,28,34]
new_day = input('no of lemonades on new day;?')
sales_w2.append(int(new_day))
sales_w1.extend(sales_w2)

sales = sales_w1 + sales_w2
sales.sort()
best_day_profit= sales[-1] * 1.05
worst_day_profit= sales[0] * 1.05
total_sales= sum(sales_w1) + sum(sales_w2)

print(f'total sales:{total_sales}')
print(f'worst day profit:{worst_day_profit}')
print(f'best day profit:{best_day_profit}')

