from abc import ABC, abstractmethod

# 1. Интерфейс посредника
class IMediator(ABC):
    @abstractmethod
    def show_message(self, user, message):
        pass

    @abstractmethod
    def add_user(self, user):
        pass

# 2. Конкретный посредник
class ChatRoom(IMediator):
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        print(f"{user.name} присоединился к чату")

    def show_message(self, user, message):
        if user not in self.users:
            print(f"{user.name} не является участником чата!")
            return
        for u in self.users:
            if u != user:
                print(f"{user.name} -> {u.name}: {message}")

# 3. Участники
class User:
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator

    def send(self, message):
        self.mediator.show_message(self, message)

# 4. Клиентский код
if __name__ == "__main__":
    chat = ChatRoom()

    user1 = User("Ереке", chat)
    user2 = User("Айгерим", chat)
    user3 = User("Нуржан", chat)

    chat.add_user(user1)
    chat.add_user(user2)
    chat.add_user(user3)

    print("\n--- Сообщения ---")
    user1.send("Сәлем, бәріңізге!")
    user2.send("Сәлем, Ереке!")
    user3.send("Қалың қалай?")
