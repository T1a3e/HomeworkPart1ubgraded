#part one
annual_salary = float(input('Enter your annual salary in Lyon: '))
portion_saved = float(input('Enter the portion of salary to be saved, as a decimal: '))
total_cost = float(input('Enter the cost of your dream home in Lyon: '))
portion_down_payment = (0.25) * total_cost #calculating how much we need to pay
current_savings = 0.0
r = 0.04
n = 0
#We adding month income until we dont have enough money
while(current_savings<portion_down_payment):
    current_savings = current_savings*r/12+(annual_salary/12)*portion_saved +current_savings #Adding month investment r/12 + 10% of month salary
    
    n = n+1
print(n)
 