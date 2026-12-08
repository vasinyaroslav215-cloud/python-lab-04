one_list = []
n = int(input("Количество элементов(больше нуля): "))
while n <= 0:
    n = int(input("Ошибка! Количество элементов должно быть больше нуля: "))
print("Введите целые числа: ")
for i in range(n):
    num = int(input(f"Элемент № {i + 1}: "))
    one_list.append(num)

start_taple = tuple(one_list)
print(f"\nИсходный кортеж: {start_taple}")

first_elem = start_taple[0]
series_length = 0
for item in start_taple:
    if item == first_elem:
        series_length += 1
    else: break

end_tuple = start_taple[series_length:]
print(f"\n---Результаты---")
print(f"Длина начальной серии числа {first_elem}: {series_length}")
print(f"Кортеж оставшихся элементов: {end_tuple}")
if len(end_tuple) == 0:
    print("Примечание: все элементы в кортеже были равны, поэтому остаток пуст.")