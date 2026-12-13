#1 завдання (foo, bar, ham)
number = int(input('Введіть ціле число: '))              #Запитуємо у користувача число і переводимо відразу в інт
if number % 3 == 0 and number % 5 == 0:                  #Якщо число ділиться і на 3 і на 5 то
    print("ham")                                         #Виводимо ХАМ
elif number % 3 == 0:                                    #Якщо на 3
    print("foo")
elif number % 5 == 0:                                    #Якщо на 5
    print("bar")
else:
    print("Введене число не ділиться без остачі.")



#2 завдання
num1 = int(input('Введіть перше число: '))                           #Запитуємо у користувача перше значення
num2 = int(input('Введіть друге число: '))                           #Друге значення
if num1 > num2:                                                      #Якщо перше більше від другого
    print('Менше число:',num2,".", "Більше число:",num1)
elif num1 < num2:                                                    #Якщо друге більше від першого
    print('Менше число:',num1,".", 'Більше число:',num2)
else:                                                                #Інакше
    print("Числа рівні.")



#3 завдання.1

nums1 = int(input('Введіть перше число: '))                         #Запитуємо у користувача числа
nums2 = int(input('Введіть друге число: '))
nums3 = int(input('Введіть третє число: '))
if nums1 > nums2:
    nums1, nums2 = nums2, nums1                                     #Просто змінюємо числа місцями
if nums2 > nums3:
    nums2, nums3 = nums3, nums2
if nums1 > nums3:
    nums1, nums2 = nums2, nums1
print(nums1, nums2, nums3)


#3 завдання.2                           ЗРОБЛЕНО ЧЕРЕЗ ЦИКЛ FOR
# nums1 = int(input('Введіть перше число: '))                         #Запитуємо у користувача числа
# nums2 = int(input('Введіть друге число: '))
# nums3 = int(input('Введіть третє число: '))
# for a in range(2):
#     if nums1 > nums2:
#         nums1, nums2 = nums2, nums1
#     if nums2 > nums3:
#         nums2, nums3 = nums3, nums2
#     print(nums1, nums2, nums3)



#4 Завдання Fizz Buzz

for x in range(1,101):
    if x % 3 == 0 and x % 5 == 0: print("fizz buzz")
    elif x % 3 == 0: print("fizz")
    elif x % 5 == 0: print("buzz")
    else:
        print(x)




#5 Завдання Boom!

for y in range(1,101):
    if y % 7 == 0 or '7' in str(y):                         #Перевіряємо також чи в цілому є число 7 в рядку.
        print('BOOM')                                       #Так як деякі числа мають 7 але не діляться на нього.
    else:
        print(y)