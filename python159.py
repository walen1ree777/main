# print("hello world")
#
# student = "Vasya"
# student_2 = student
# print(student, student_2)
# student = "Anna"
# print(student, student_2)
# student_2 = 52
import string
from re import search
from string import punctuation


# number: int = 42
# print(number)
# number = "Vasya"
# print(number)


#Тип данных
#int integer целые числа
# n = 25
# n = -25
# n = 100000000
# m = 1_000_000_000
# n = 0


#float дробные числа, десятичная дробь, число с плавающей точкой
# n = 5.2
# n = .5
# n = 5.
# n = -1_000_000.000_5
#
#
#
# # complex комплексные числа
# n = 5 + 3j
#
#
#
# # str string строка
# some_string = "Vasya"
# some_string = 'vasya'
# some_string = """vasya"""
# some_string = ""
#
#
# # byte str строка байт
# some_string = b"Vasya"
# some_string = b'vasya'
# some_string = b"""vasya"""
# some_string = b""
#
# # bool boolen логическое значение, булево значение
# is_smart = False
# is_stupid = True
#
#
# # None type
# tank = None
#
#
#
# # коллекции
# some_list = ["vasya", [True, "petya"]]   # list список
# some_tuple = ("vasya", [True, "petya"))   #tuple кортеж
# some_set = {"vasya", [True, "petya"}}   #set множество
# some_set = frozenset({"vasya", 23, [True, "petya"}})  #frozenset неизменяемое множество
# some_dict = {"name: "vasya", "age": 15}   #dict dictionary словарь

# print(2+2)
# print(2-2)
# print(2*2)
# print(10 / 3)
# print(10 / 5)
# print(10 % 3) #остаток деления
# print(10 // 3) #целая часть от деления
# print(2 ** 10) #возвести в степень
# print(10 ** 0,5) #4.0
# print("2" + "2")  #22
# print(int("2") + int("2"))  #4
# a = input("Первое число:")
# b = input("Второе число:")
# print(a + b)
# print(int(a) + int(b))

# a = int(input("Первое число:"))
# b = int(input("Второе число:"))
# print(a + b)




# a = int(input("Первое число:"))
# action = input("Что надо сделать? (+,-,*,/,:)")
# b = int(input("Второе число:"))
# if action == "+":
#     print(a +b)
# elif action == "-":
#     print(a - b)
# elif action == "*":
#     print(a * b)
# elif action == "/":
#     print(a / b)
# else:
#     print("Неизвестная команда")


# print( 2 + 2 * 2)
# print((2 + 2) * 2)
# print(2 * 2 ** 3)



#Приоритет операций
# ()
# **
# * / % //
# +-
# ""


# x = 5
# while x < 10:
#     if x == 5:
#         break
#     print(x)
#     x += 1




# пользователь вводит с клавиатуры два числа
# гарантируется что первое число пользователь всегда вводит меньше чем второе
# нужно показать все числа в указанном диапазоне


# a = input("Первое число:")
# b = input("Второе число:")
# while a <= b:
#     print(a)
#     a += 1



# a = int(input("Первое число:"))
# b = int(input("Второе число:"))
# while a <= b:
#     if a % 2 !=0:
#      print(a)
#      a += 1


# a = int(input("Первое число:"))
# b = int(input("Второе число:"))
# if a % 2 == 0:
#     a += 1
#     while a <= b:
#         print(a)
#         a += 2


# a = input("Первое число:")
# b = input("Второе число:")
# if a > b:
#     a, b, = b, a
#     while b >= a:
#         print(b)
#         b -= 1



# a = input("Первое число:")
# b = input("Второе число:")
# summ_of_range = 0
# count = b - a + 1
# while a <= b:
#     summ_of_range += a
#     a += 1
# print(f"Сумма чисел: {summ_of_range}")
# print(f"Среднее арифмитическое число: {summ_of_range / count}")





# import random
# print(random.random())
# print(random.randint(1 , 100))
#
# students = ["Vasya", "Petya", "Bob", "John"]
# print(students[random.randint(0, len(students) - 1)])
# print(random.choice(students))
# print(random.choices(students, [10, 20, 100, 1]))
#
#
# print(students)
# random.shuffle(students)
# print(students)







# import random
#
# print("Привет! Тебе нужно угадать число от 1 до 1000")
# print("У тебя будет 15 попыток. Удачи!")
#
# random_number = random.randint(1, 1000)
#
# attempts = 15
#
# while True:
#     print(f"Осталось попыток: {attempts}")
#     user_number = int(input("Выбери число от 1 до 1000:"))
#     if user_number == random_number:
#         print("Ураа! ТЫ угадал")
#         break
#     elif user_number > random_number:
#         print("Ваше число БОЛЬШЕ загаданного.")
#     else:
#         print("Ваше число МЕНЬШЕ загаданного.")
#
#     attempts -= 1
#     if attempts <= 0:
#         print("Попытки закончились")
#         break



# print(range(5)) #range(0, 5)
# print(*range(5)) #0 1 2 3 4
# print(*range(5, 10)) #5 6 7 8 9
# print(*range(5, 10, 2)) #5 7 9
# print(*range(5, 10, -1))
#
#
#
# for _ in range(5):
#     print("Vasya")


# for i in range(5, 10):
#      if i ==5:
#          continue
#      print(i)




# n = int(input("Ведите число:"))
# factorial_result = 1
#
# for number in range(1, n + 1):
#     factorial_result *= number
#
#     print(factorial_result)

# line_size = int(input("Длина линии:"))
# print("*" * line_size)




# some_string = "vasya"
#
# for char in some_string:
#     print(char)


# some_list = ["vasya", "petya", "bob"]
#
# for elem in some_list:
#     print(elem)



# for i in "abc":
#     for j in "123":
#         print(i, j)





# for a in range(1, 10):
#     for b in range(1, 10):
#         print(f"{b} * {a} = {a * b}\t\t", end="")
#     print()


# while True:
#     print("1. Рубли в доллары")
#     print("2.Рубли в биткоины")
#     print("3.Доллары в рубли")
#     print("4.Доллары в биткоины")
#     print("5.Биткоины в рубли")
#     print("6.Биткоины в доллары")
#     print("0.Выход")
#     user_choice = input("Ваш выбор(только номер):")
#     if user_choice == "0":
#         print("Пока")
#         break
# value = float(input("Введите номинал, который надо перевести:"))
# match user_choice:
#     case "1": print(f"RUB{value}  = ${value * 0.012}")
#     case "2": print(f"RUB{value} = BTC{value * 0.00000011}")
#     case "3": print(f"${value} = RUB{value * 83,65}")
#     case "4": print(f"${value} = BTC{value * 0.0000089}")
#     case "5": print(f"BTC{value = RUB{value * 9_214_123}")






# try:
#     a = int(input("Первое число:"))
#     b = int(input("Второе число:"))
#     print(a / b)
#     print("ok")
# except ZeroDivisionError:
#     print("На 0 делить нельзя!!!")
# except ValueError:
#     print("Некорректный ввод числа")
# except:
#     print("Ой, что-то пошло не так.")
# finally:
#     print("код внутри finally")
#     print("Код после проверки try/except")


# while True:
#     try:
#         n = int(input("Дай число:"))
#         break
#     except:
#         pass








# def first_function():
#     print("Vasya")
#     print("Petya")
#     print("Bob")
#     first_function()
# def second_function():
#     return "hello world"
# second_function()
# print(second_function())


# функции с аргументами
# def square_area(size):
#     return size**2
#
# print(square_area(8))



#
# def square_triangle(a,b,c):
#     p = (a + b +c) / 2
#     return math.sqrt(p +(p - a) * (p - b) * (p - c))
# print(square_triangle(2,3,4))



# def recangel_perimeter(width: int , height: int ):
#     return(width + height) * 2



#
# def jobs_cite():
#     print("""""Don't let the noise of other's opinions""""")
#     print("""\tdown out your own inner voice""")
#     print("""\t\t\t\t\t\tSteve Jobs""")
#
# jobs_cite()



# def odd_numbers_from_range(start: int, finish: int):
#     for num in range(start, finish +1):
#         if num %2 != 0:
#             print(num)
# odd_numbers_from_range(5, 20)





# def get_maximal_of_four(a, b, c, d):
#     biggest_number = a
#     for current_number in (b, c, d):
#         if current_number > biggest_number:
#             biggest_number = current_number
#     return biggest_number
#
# assert get_maximal_of_four(5,6,1,6) == 6
# assert get_maximal_of_four(-5, -6, -1, -6) == -1
# assert get_maximal_of_four(5, 6, 10, 6) == 10
# assert get_maximal_of_four(0, 0, 0, 0,) == 0
#
# print(get_maximal_of_four(5, 6, 1, 6))


# def get_summ_from_range(start: int, finish: int):
#     result = 0
#     for n in range(start, finish +1):
#         result += n
#         return result
# assert get_summ_from_range(1, 5) == 15
# assert get_summ_from_range(4, 5) == 9
# assert get_summ_from_range(3, 5) == 12
# assert get_summ_from_range(0, 0) == 0








# print(arr.index(56))
# print(arr)
#
# arr.remove(600) #если элемента нет будет исключение\
# print(7 in arr)






# print(arr)
# arr.extend(["Vasya", "Petya", "Bob"])   #расширить список другими значениями
# print(arr)
#
# print(arr + [1,3,4])
# print(arr)
#
# arr.reverse() #переворот, отзеркаливание
# print(arr)
#
# arr.sort()

#
# arr = [3, 5, 67,456,56,7,45,645,3]
# arr.sort()
# print(arr)





# all_numbers = []
# while True:
#     user_number = int(input("Число: "))
#     if user_number == 0:
#         break
#     all_numbers.append(user_number)
#
# print(f"Список: {all_numbers}")
# print(f"Cумма чисел: {sum(all_numbers)}")
# print(f"Среднее арифмитическое чисел: {sum(all_numbers) / len(all_numbers)}")
#
#
#
#
# all_numbers = []
# while True:
#     try:
#         user_number = int(input("Число: "))
#     except ValueError:
#         print("Требуются только целые числа:")
#         continue
#     if user_number == 0:
#         break
#     all_numbers.append(user_number)
# search_number = int(input("Число которое надо посчитать: "))
# print(all_numbers.count(user_number))





# def get_product_of_number(arr: list[int]) -> int:
#     result = 1
#     for elem in arr:
#         result = result * elem
#
# assert get_product_of_number([1,2,3]) == 6
# assert get_product_of_number([1,2]) == 2
# assert get_product_of_number([1,-2]) == -2
# assert get_product_of_number([-1,-1,-1]) == -1
# assert get_product_of_number([-1,-1]) == 1
# assert get_product_of_number([1,2,0]) == 0
# assert get_product_of_number([1,2,3]) == 6
# assert get_product_of_number([]) == 0




# import random
#
#
# arr = [random.randint(1, 10)] * 10
# print(arr)




# """
# Сделать список из 10 случайных чисел от 1 до 10
# """
# # # способ 1
# # import random
# #
# #
# # random_numbers = []
# # for _ in range(10):
# #     random_numbers.append(random.randint(1, 10))
# # print(random_numbers)
# #
# #
# # # способ 2  генератор списка    (List Comprehensions)
# # random_numbers = [random.randint(1, 10) for _ in range(10)]
# # print(random_numbers)
#
#
#
#
# # генераторы
# arr = [n**2 for n in range(10)]     # 0 1 2 3 4 5 6 7 8 9
# print(arr)                          # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
#
# arr = [n*2 for n in range(10)]     # 0 1 2 3 4 5 6 7 8 9
# print(arr)                          # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
#
# all_numbers = [34, 56,67,34,56,23,54,23,35456,56,5,67,2]
# arr = [n*2 for n in all_numbers]
# print(arr)              # [68, 112, 134, 68, 112, 46, 108, 46, 70912, 112, 10, 134, 4]
#
#
# all_numbers = [34, 56,67,34,56,23,54,23,35456,56,5,67,2]
# arr = [n*2 for n in all_numbers if n % 2 == 0]
# print(arr)          # [68, 112, 68, 112, 108, 70912, 112, 4]


# import random
# random_numbers = [random.randint(-10, 10) for _ in range(20)]
#
# even_numbers = []
# odd_numbers = []
# negative_numbers = []
# positive_numbers = []
#
# for n in random_numbers:
#     if n % 2 ==0:
#         even_numbers.append(n)
#     else:
#         odd_numbers.append(n)
#     if n > 0:
#         positive_numbers.append(n)
#     elif n < 0:
#         negative_numbers.append(n)
# print(random_numbers)
# print(f"Четные: {even_numbers}")
# print(f"Нечетное: {odd_numbers}")
# print(f"Положительные: {positive_numbers}")
# print(f"Отрицательные: {negative_numbers}")



# import random
# random_numbers = [random.randint(-10, 10) for _ in range(20)]
# negatives = evens = odds = 0
#
# for n in random_numbers:
#     if n % 2 == 0:
#         evens += n
#     else:
#         odds += n
#     if n < 0:
#         negatives += n
# print(random_numbers)
# print(f"Сумма четных: {evens}")
# print(f"Сумма нечетных: {odds}")
# print(f"Сумма отрицательных: {negatives}")





# def task_1_string(some_string:str): -> tuple[int,int,int]:
#     digits = punctuations = exclamations = 0
#
#     for char in some_string:
#         if char.isdecimal():
#             digits += 1
#         elif char in string.punctuation:
#             punctuations += 1
#             if char == "!":
#                 exclamations += 1
#    return digits, punctuations, exclamations
#
# assert task_1_string("asdas123asd") == (3, 0, 0)
# assert task_1_string("asdas123asd!!!") == (3, 3, 3)
# assert task_1_string("asdas123a()sd") == (3, 3, 1)
# assert task_1_string("asdasasd") == (0, 0, 0)



#11.11.25
# """""
# Пользователь вводит с клавиатуры
# строку. Посчитайте кол-во букв и цифр в строке. Выведите оба количества на
# экран.
# """""
# user_string = input("Строка: ")
# letters = digits = 0
# for char in user_string:
#     if char.isalpha():
#         letters += 1
#     elif char.isdigit():
#         digits += 1
# print(f"Букв: {letters}")
# print(f"Цифр: {digits}")
#
#
#
#
# user_string = input("Строка: ")
# search_symbol = input("Символ для поиска: ")
# print(user_string.count(search_symbol))
#
#
#
#
# def get_capitalize(string):
#     return string.capitalize()

"""""""""
Реализуйте следующую функцию:
Функция принимает строку и возвращает ее езмененную версию:
Каждая первая буква предложения должна быть больше
"""""""""
# def get_correct_sensetences(some_string: str) -> str:
#     result_string = ""  #итоговая строка
#     current_sentence = "" #текущее предложение
#     for cgar in some_string: #перебираем каждый символ
#         current_sentence += char #символ добавления в текущее предложение
#         if char in ".!?":   #если данный символ является одним из .!?
#             start_letter_index = 0
#             for symbol in current_sentence[:start_letter_index] + current_sentence[start_letter_index].upper() + current_sentence[start_letter_index:]
#             result_string += current_sentence[0].upper() + current_sentence[1:]
#             return result_string
#
# assert get_correct_sensetences("Вася пришел к Маше")
# assert get_correct_sensetences("Вася. пришел. к Маше")
# assert get_correct_sensetences("") == ""
# assert get_correct_sensetences("Петя.") == "Петя."
# assert get_correct_sensetences("петя.") == "Петя."
# assert get_correct_sensetences("маша и петя! вася и маша?") == "Маша и петя! Вася и Маша?"




"""""""""
Функция принимает строку и возвращает список из слов длиннее 6 символов.
"""""""""
# def get_words_bigger_than_6_letter(some_string: str) -> str:
#     big_words = []  #сюда будем кидать большие слова
#     current_word = ""  #здесь будемм набирать текущее слово
#     for char in some_string:   #перебираем все символы строки
#         if char.isalpha():     #если символ является буквой
#             current_word += char   # добавляем букву в текущее слово
#         else:
#             if len(current_word) > 6:
#                 big_words.append(current_word)
#                 current_word = ""
#
#     return big_words
#
#
#
# assert get_words_bigger_than_6_letter("Вася взял маркер.") == []
# assert get_words_bigger_than_6_letter("Вася ('взял') маркер.") == []
# assert get_words_bigger_than_6_letter("Вася 1241314 маркер.") == []
# assert get_words_bigger_than_6_letter("Вася возвращает маркер.") == ['возвращает']
# assert get_words_bigger_than_6_letter("Вася 'возвращает' маркер.") == ['возвращает']
# assert get_words_bigger_than_6_letter("Вася 'возвращает' маркер123.") == ['возвращает']
# assert get_words_bigger_than_6_letter("Вася принимает b 'возвращает' маркер123.") == ['принимает','возвращает']
# assert get_words_bigger_than_6_letter("Вася сине-белый") == []




# """""""""
# Сделайте функцию Шифр Цезаря.
# Функция принимает строку и сдвиг.
# Возвращает зашифрованный текст с учетом сдвига.
# Регистр сохраняется
#
# Маша 2
# ->
# Овъв
#
# Вася 3
# ->
# Егфв
#
# """""
#
# def cesarus_cipher(some_string: str, step: int) -> str:
#     alphabet = 'йцукенгшщзхъфывапролджэячсмитьбю'   #алфавит
#     result_string = ""                                #сюда будем кидать зашифрованный текст
#     for char in some_string:                          #перебираем все символы во входящей строке
#         char_index = alphabet.find(char.lower())      #делаем символ мелким и изем его индекс в алфавите, -1, если сомвола нет в алфавите
#         new_index = char_index + step                 #
#
#         if char.isupper():
#             result_string += alphabet[new_index].upper()
#         else:
#             result_string += alphabet[new_index]
#
#             return result_string
#
# assert cesarus_cipher("Маша", 2) == "Овъв"
# assert cesarus_cipher("Вася", 3) == "Егфв"
# assert cesarus_cipher("вася", 3) == "егфв"
# assert cesarus_cipher("вася", 33) == "вася"
# assert cesarus_cipher("вася", 36) == "вася"
# assert cesarus_cipher("вася маша", 1) == "гбта й нбщб"
#
#
#
#
#
#
# """"""""""
# Области видимости
# """""""""""
# #случай 1
# def f():
#     print(x)  #1
#
#
#
# x = 1
# print(x) #1
# f()
# x += 1
# print(x)  #1





# x = 1
# print(x)
# f()
# x += 1
# print(x)

import tkinter as tk
def update_display():
    pass
def update_timer():
    pass
def start(event=None):
    pass
def click():
    print("ТЫКНУЛИ!!!!")


score = 0                   #счетчик кликов
timer = 100                 #таймер, будет уменьшаться
game_is_running = False     #находимся в игре или нет

main_screen = tk.Tk()       #создаем экземпляр окна
main_screen.geometry("600x800")  #даем размеры окну по ширине и высоте
main_screen.title("clicker!!!")  #надпись сверху окна
main_screen.config(bg="black")   #изменяем свойство окна

hello_label = tk.Label(          #создаем надпись
    master=main_screen,           #на главном экране
    text = "Нажми на 'enter', чтобы начать игру",   #текст
    fg="#00ffff",             #цвет текста
    bg="black",              #цвет фона
    font=("Comic Sans MS", 24)     #название шрифта и размер

)
hello_label.pack()              #располагаем элемент на окне

score_text = tk.Label(  # создаем надпись
    master=main_screen,  # на главном экране
    text=f"Время: {timer}",  # текст
    fg="#00ffff",  # цвет текста
    bg="black",  # цвет фона
    font=("Comic Sans MS", 24)  # название шрифта и размер
)
score_text.pack()  # располагаем элемент на окне


img_1 = tk.PhotoImage(file="77/1.png")
img_2 = tk.PhotoImage(file="77/2.png")
img_3 = tk.PhotoImage(file="77/3.png")
img_4 = tk.PhotoImage(file="77/4.png")

bomb_button = tk.Button(
    master=main_screen,
    image=img_1,
    bg="black",
    activebackground="#101010",
    command=click
)
bomb_button.pack()


main_screen.mainloop()      #чтобы окно не закрывалось


"""""""""
ads
"""""""""































