import sys

# Check if the salary argument is provided
if len(sys.argv) != 2:
    print("Usage: python bonus_calc.py <salary>")
    sys.exit(1)

# Get the salary from command-line argument
salary = float(sys.argv[1])

# Calculate 10% bonus
bonus = salary * 0.10

# Calculate total salary
total_salary = salary + bonus

# Display the results
print("Employee Salary:", salary)
print("Bonus Amount:", bonus)
print("Total Salary after adding bonus:", total_salary)
