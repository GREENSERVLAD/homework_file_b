# # Завдання 5
# # Напишіть програму, яка реалізує керування бібліотекою книжок за допомогою текстового файлу library.txt. Програма повинна надавати користувачеві меню з можливими діями:
# # Додати нову книжку - користувач вводить назву книжки и за автора, програма додає їх у файл.
# # Переглянути всі книги - програма завантажує і відображає всі книги, збережені у файлі.
# # Пошук книги за автором - користувач вводить ім'я автора, програма виводить усі книги цього автора.
# # Видалити книгу - користувач вводить назву книги, і програма видаляє її з файлу, якщо вона існує.
# # Вихід - завершує виконання програми.
import os
import pickle
# library="library.txt"
# def addbook():
#     book=input("Введіть назву книжки: ")
#     author=input("Введіть автора книги: ")
#     if not book or not author:
#         print("Поле запису книги або автора не може бути порожнім")
#         return
#     with open(library, "a", encoding="utf8") as file1:
#         file1.write(f"{book} | {author}\n")
# def allbooks():
#     if not os.path.exists(library) or os.path.getsize(library) == 0:
#         print("В Бібліотеці немає книг")
#     print("Список усіх книг в бібліотеці: \n")

#     with open(library, "r", encoding="utf8") as file1:
#         books=file1.readlines()
#         if not books:
#             print("Бібліотека порожня")
#             return
#         for i, j in enumerate(books, 1):
#             cleaned=j.strip()
#             if cleaned:
#                 try:
#                     title, author = j.strip().split('|', 1)
#                     print(f"{i:3d}. {title} - {author}")
#                 except ValueError:
#                     print("Пропущено пошкодженний рядок")
# def findbooks():
#     authorsearch=input("Введіть ім'я автора для пошуку його книг: ")
#     if not authorsearch:
#         print("Необхідно ввести ім'я автора для пошуку його книг")
#         return
#     found= False
#     print("Результати пошуку: ")
#     try:
#         with open(library, "r", encoding="utf8") as file1:
#             for i in file1:
#                 cleaned=i.strip()
#                 if cleaned:
#                     try:
#                         title, author = cleaned.split('|', 1)
#                         if authorsearch.lower() in author.lower():
#                             print(f"{title} - {author}")
#                             found=True
#                     except ValueError:
#                         pass
#     except FileNotFoundError:
#         print("Бібліотека порожня")
#     if not found:
#         print("Книг за цим автором не знайдено")

# def deletebook():
#     delete=input("Введіть назву книги для її видалення: ").strip()
#     if not delete:
#         print("Щоб видалити книгу треба ввести назву")
#         return
#     if not os.path.exists(library) or os.path.getsize(library) == 0:
#         print("Бібліотека порожня")
#         return
#     lines=[]
#     found = False
#     try:    
#         with open(library, "r", encoding="utf8") as file1:
#             lines=file1.readlines()
#         with open(library, "w", encoding="utf8") as file1:
#             for i in lines:
#                 cleaned= i.strip()
#                 if cleaned:
#                     try:                    
#                         title, author = cleaned.split('|', 1)
#                         if title.strip().lower() == delete.lower():
#                             found=True
#                             print(f"Книгу видалено: {title} - {author}")
#                             continue
#                     except ValueError:
#                         pass
#                     file1.write(i)
#         if not found:
#             print("Книгу за назвою не знайдено")
#         else:
#             print("Видалено")
#     except Exception as e:
#         print(f"Помилка при видалені: {e}")
# def menu():
#     while True:
#         print('''Введіть номер дії:
#         1. Додати нову книжку
#         2. Переглянути всі книги
#         3. Пошук книги за автором
#         4. Видалити книгу
#         5. Вихід
#         ''')
#         choice=input()
#         if choice=="1":
#             addbook()
#         elif choice=="2":
#             allbooks()
#         elif choice=="3":
#             findbooks()
#         elif choice=="4":
#             deletebook()
#         elif choice=="5":
#             print("Вихід з програми...")
#             break
#         else:
#             print("Введіть від 1 до 5")
# menu()
# Завдання 6
# Напишіть програму, яка реалізує керування музичною колекцією за допомогою текстового файлу music_collection.dat. Програма повинна надавати користувачеві меню з можливими діями:
# Додати новий альбом користувач вводить назву альбому, виконавця і рік випуску, програма додає їх у файл.
# Переглянути всю колекцію програма завантажує і відображає всі альбоми, збережені у файлі.
# Пошук альбомів за виконавцем користувач вводить ім'я виконавця, програма виводить усі альбоми цього виконавця.
# Видалити альбом користувач вводить назву альбому, і програма видаляє його з файлу, якщо він існує.
# Вихід - завершує виконання програми.

librarydat="D:/python/file/music_collection.dat"
def load():
    if not os.path.exists(librarydat):
        return []
    try:
        with open (librarydat, "rb") as file1:
            return pickle.load(file1)
    except:
        return []
def save(data):
    with open(librarydat, "wb") as file1:
        pickle.dump(data, file1)

def addalbum():
    name=input("Введіть назву альбому").strip()
    author=input("Введіть ім'я автора: ").strip()
    year=input("Введіть рік випуску альбому: ").strip()
    if not name or not author or not year:
        print("Поле запису не може бути порожнім")
        return
    collection= load()
    collection.append(f"{name} | {author} | {year}")
    save(collection)
    print("Додано до списку")
def allalbums():
    collection=load()
    if not collection:
        print("Список пустий")
        return
    for i, j in enumerate(collection, 1):
        print(f"{i}. {j}")
def find():
    author=input("Введіть ім'я автора: ").lower()
    collection = load()
    Found = False
    for i in collection:
        if author in i.lower():
            print(i)
            Found=True
    if not Found:
        print("Не знайдено")
def delete():
    album=input("Введіть назву альбому: ").strip().lower()
    collection = load()
    newcollection = []
    deleted = False
    for i in collection:
        if i.lower().startswith(album + " |"):
            print(f"Видалено: {i}")
            deleted= True
        else:
            newcollection.append(i)
    save(newcollection)
    if not deleted:
        print("Не знайдено")
def menu():
    while True:
        print('''Введіть номер дії:
        1. Додати новий альбом
        2. Переглянути всі альбоми
        3. Пошук альбому за автором
        4. Видалити альбом
        5. Вихід
        ''')
        choice=input()
        if choice=="1":
            addalbum()
        elif choice=="2":
            allalbums()
        elif choice=="3":
            find()
        elif choice=="4":
            delete()
        elif choice=="5":
            print("Вихід з програми...")
            break
        else:
            print("Введіть від 1 до 5")
menu()   

    





        
