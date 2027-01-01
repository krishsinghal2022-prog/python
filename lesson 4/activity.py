first_feild = 30
second_feild = 40
third_feild = 55
fourth_feild = 60
fifth_feild  = 75

total = first_feild + second_feild + third_feild + fourth_feild + fifth_feild
print("total: ",total)

average = total/5
print("average: ",average)

price_per_kg = 15
earnings = total * price_per_kg
print("earnings: ",earnings)

bags = total // 25
print("amount of 25 kg bags: ",bags)

leftover = total % 25
print("Leftover: ",leftover)

last_year = 500

x = total > last_year
y = total == last_year
z = total >= last_year

print("Is better than last year? ",x)
print("Same as last year?",y)
print("atleast as good?",z)

total += 30
print("After bonus crop: ",total)

total -= 15
print("after stroing seeds: ",total)

bags = total // 25
print("final bags packed: ",bags)


