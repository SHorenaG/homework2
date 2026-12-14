import math

a = int(input("შეიყვანეთ პირველი კათეტი: "))
b = int(input("შეიყვანეთ მეორე კათეტი: "))

c = math.sqrt(a**2 + b**2)
S = (a * b) / 2

print("ჰიპოტენუზის სიგრძეა:", c)
print("სამკუთხედის ფართობია:", S)



seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
seconds = seconds % 60

print("საათი:", hours)
print("წუთი:", minutes)
print("წამი:", seconds)