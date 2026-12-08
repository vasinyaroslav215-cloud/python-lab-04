my_list = []

print("Введите 10 целых чисел:")

for i in range(10):
    num = int(input(f"Введите число № {i+1}:"))
    my_list.append(num)
print(f"Вы ввели числа: {my_list}")

count = 0
proiz = 1
found = False
for number in my_list:
    if number > 0:
        count += 1
        proiz *= number
        found = True
if found == True:
    result = (count, proiz)
else:
    result = (0, 0)
print(f"Результат: {result}")