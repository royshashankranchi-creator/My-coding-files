# 🏁 Pit Stop Timing Optimizer 🔧
#
# 1. Ask the user for the total race time in seconds.
# 2. Ask how many pit stops were made.
# 3. Ask for the average pit stop duration (in seconds).
#
# Then:
# - Calculate the total pit stop time.
# - Calculate the percentage of the race spent in the pits.
# - Round the percentage to 2 decimal places.
#
# Finally, print all of the following:
# - Total pit stop time in seconds
# - Percentage of race time if pit time > 5% of the race: "You need a new pit crew. 🛠️"
name= float(input('total race time'))
pits= input('how many pit stop were made ?: ')
duration= float(input('average pit stop duration ?: '))

stop_time= float(pits) * float(duration)
percentage_pit_time= (stop_time / name) * 100

print("/n--- pit stop summary ---")
print(stop_time)
print(f'{percentage_pit_time:.2f}%')
if percentage_pit_time > 5:
    print("You need a new pit crew. 🛠️")
