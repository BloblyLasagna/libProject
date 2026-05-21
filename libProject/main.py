from menu import ConsoleMenu, MenuOption


def hello():
    return "Привет!"


menu = ConsoleMenu("Главное меню")

menu.add_option(MenuOption("Поздороваться", hello))

menu.display()

choice = int(input("Выберите пункт: "))

result = menu.choose(choice)

print(result)