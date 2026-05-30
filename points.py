# ☕️ Loyalty Points Engine Challenge
#
# RULES:
# • Each whole dollar spent earns 3 points
# • Tiers:
#     < 100 pts   →  Bronze
#     100-499 pts → Silver
#     ≥ 500 pts   →  Gold
#
# STEPS:
# 1. Define earn_points(price) → returns points for one purchase
# 2. Define tier_label(points) → returns "Bronze" / "Silver" / "Gold"
# 3. Given the hard-coded list `purchases`,
#    loop through it, call earn_points() for each amount,
#    and add the result to total_points.
# 4. After the loop, call tier_label(total_points)
# 5. Print 'Loyalty Summary':
#       • Total dollars spent
#       • Total points earned
#       • Final tier

# Purchase history (e.g., 3.75, 7.20, etc.)
purchases = [3 ,40 ,100 ,544 ,1010 ,320]

def earn_points(price):
    dollars = int(price)
    return dollars * 3

def tier_label(points):
    if points > 500 :
        return "gold"
    elif points >= 100 :
        return " silver" 
    else :
        return "bronze"

total_points = 0
total_spent = 0

for amount in purchases :
    total_points += earn_points(amount)
    total_spent += amount

final_tier = tier_label(total_points)

print("Loyalty Summary:")
print(f"• Total dollars spent: ${total_spent:.2f}")
print(f"• Total points earned: {total_points}")
print(f"• Final tier: {final_tier}")




