n = int(input("Нужное количество элементов: "))
orig_list = []
print("Введите элементы:")
for i in range(n):
    num = float(input(f"Элемент №{i + 1}:"))
    orig_list.append(num)
print(f"Исходный список: {orig_list}")

sum_plus = 0.0
for num in orig_list:
    if num > 0:
        sum_plus += num
modul_list = [abs(x)for x in orig_list]
max_modul = max(modul_list)
min_modul = min(modul_list)
index_max = modul_list.index(max_modul)
index_min = modul_list.index(min_modul)

start_index = min(index_max, index_min) + 1
end_index = max(index_max, index_min)

if start_index >= end_index:
    proiz_between = 1.0 
    print("Между модулями нет чисел")
else:
    proiz_between = 1.0

    for num in orig_list[start_index:end_index]:
        proiz_between *= num

copy_list = orig_list.copy()
copy_list.sort(reverse=True)

print("\n---Результаты---")
print(f"Сумма положительных элементов: {sum_plus:.3f}")
print(f"Произведение элементов между макс. и мин. модулями: {proiz_between:.3f}")
print(f"Исходный список: {orig_list}")
print(f"Измененный список: {copy_list}")