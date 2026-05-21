import unittest
from menu import ConsoleMenu, MenuOption, InputHandler


class TestMenu(unittest.TestCase):

    def test_add_option(self):
        menu = ConsoleMenu("Главное меню")

        option = MenuOption("Тест", lambda: "OK")
        menu.add_option(option)

        self.assertEqual(len(menu.options), 1)

    def test_choose_option(self):
        menu = ConsoleMenu("Меню")

        option = MenuOption("Пункт", lambda: "Работает")
        menu.add_option(option)

        result = menu.choose(1)

        self.assertEqual(result, "Работает")

    def test_invalid_choice(self):
        menu = ConsoleMenu("Меню")

        with self.assertRaises(ValueError):
            menu.choose(5)

    def test_get_int(self):
        result = InputHandler.get_int("123")

        self.assertEqual(result, 123)

    def test_get_int_error(self):
        with self.assertRaises(ValueError):
            InputHandler.get_int("abc")


if __name__ == "__main__":
    unittest.main()