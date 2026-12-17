# a = int(input("Введіть перше число: "))
# b = int(input("Введіть друге число: "))
# if a > b:
#    print(a)
# elif a < b:
#    print(b)
# else:
#    print('a == b')

# a, b ,c = map(int, input("Введіть три числа через пробіл: ").split())
# if a > b:
#     if a > c:
#         print(a)
#     elif a < c:
#         print(c)
#     else:
#         print('a == c')
# elif b > a:
#     if b > c:
#         print(b)
#     elif b < c:
#         print(c)
#     else:
#         print('b == c')
# else:
#     print('a == b == c')

# if a > b and a > c:
#     print(a)
# elif b > a and b > c:
#     print(b)
# elif c > a and c > b:
#     print(c)
# else:
#     print('a == b == c')

# if a > b:
#     print(a)
# if a < b:
#     print(b)

# for i in range(1, 11):
#     if i % 2 == 0:
#         print(i)

a = int(input("Введіть число: "))
suma = 0
for i in range(1, a + 1):
    suma = suma + i  # suma += i
