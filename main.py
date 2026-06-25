print("=" * 55)
print("        Cloud Server Cost Calculator")
print("=" * 55)

cost_per_hour = 0.51

cost_per_day = cost_per_hour * 24
cost_per_week = cost_per_day * 7
cost_per_month = cost_per_day * 30

budget = 918
days = budget / cost_per_day

print()
print(f"Cost per Hour  : ${cost_per_hour:.2f}")
print(f"Cost per Day   : ${cost_per_day:.2f}")
print(f"Cost per Week  : ${cost_per_week:.2f}")
print(f"Cost per Month : ${cost_per_month:.2f}")

print()
print(f"With a budget of ${budget},")
print(f"The server can run for approximately {days:.0f} days.")

print()
print("Calculation Summary")
print("-" * 30)
print(f"Hourly Cost × 24 = ${cost_per_day:.2f}")
print(f"Daily Cost × 7 = ${cost_per_week:.2f}")
print(f"Daily Cost × 30 = ${cost_per_month:.2f}")
print(f"${budget} ÷ ${cost_per_day:.2f} = {days:.0f} days")

print()
print("Thank you for using Cloud Server Cost Calculator!")