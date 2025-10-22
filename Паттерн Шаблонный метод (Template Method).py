from abc import ABC, abstractmethod

class Beverage(ABC):
    def prepare_recipe(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        if self.customer_wants_condiments():
            self.add_condiments()

    def boil_water(self):
        print("Кипятим воду")

    def pour_in_cup(self):
        print("Наливаем в чашку")

    @abstractmethod
    def brew(self):
        pass

    @abstractmethod
    def add_condiments(self):
        pass

    def customer_wants_condiments(self):
        answer = input("Хотите добавить ингредиенты? (y/n): ").lower()
        return answer == 'y'

class Tea(Beverage):
    def brew(self):
        print("Завариваем чай")

    def add_condiments(self):
        print("Добавляем лимон")

class Coffee(Beverage):
    def brew(self):
        print("Завариваем кофе")

    def add_condiments(self):
        print("Добавляем сахар и молоко")

class HotChocolate(Beverage):
    def brew(self):
        print("Растапливаем шоколад")

    def add_condiments(self):
        print("Добавляем сливки и маршмеллоу")

if __name__ == "__main__":
    print("=== Приготовим чай ===")
    tea = Tea()
    tea.prepare_recipe()

    print("\n=== Приготовим кофе ===")
    coffee = Coffee()
    coffee.prepare_recipe()

    print("\n=== Приготовим горячий шоколад ===")
    choco = HotChocolate()
    choco.prepare_recipe()
