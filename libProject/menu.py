class MenuOption:
    def __init__(self, text, action):
        self.text = text
        self.action = action

    def execute(self):
        return self.action()


class ConsoleMenu:
    def __init__(self, title):
        self.title = title
        self.options = []

    def add_option(self, option):
        self.options.append(option)

    def display(self):
        print(self.title)

        for i, option in enumerate(self.options, start=1):
            print(f"{i}. {option.text}")

    def choose(self, index):
        if index < 1 or index > len(self.options):
            raise ValueError("Неверный пункт меню")

        return self.options[index - 1].execute()


class InputHandler:
    @staticmethod
    def get_int(value):
        if not str(value).isdigit():
            raise ValueError("Введите число")

        return int(value)

    @staticmethod
    def get_string(value):
        return str(value)