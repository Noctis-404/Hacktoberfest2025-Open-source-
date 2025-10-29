units = int(input())
bill = 0

if units > 400:
    bill += (units - 400) * 8
    units = 400
if units > 300:
    bill += (units - 300) * 7
    units = 300
if units > 200:
    bill += (units - 200) * 6
    units = 200
if units > 100:
    bill += (units - 100) * 5
    units = 100
if units > 0:
    bill += units * 4

total_bill = bill + (0.10 * bill)
print(round(total_bill, 1))
