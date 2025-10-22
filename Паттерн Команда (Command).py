from abc import ABC, abstractmethod


class ICommand(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

class Light:
    def turn_on(self):
        print("Свет включен")

    def turn_off(self):
        print("Свет выключен")

class Door:
    def open(self):
        print("Дверь открыта")

    def close(self):
        print("Дверь закрыта")

class Thermostat:
    def increase_temp(self):
        print("Температура увеличена")

    def decrease_temp(self):
        print("Температура уменьшена")

class TV:
    def turn_on(self):
        print("Телевизор включен")

    def turn_off(self):
        print("Телевизор выключен")


class LightOnCommand(ICommand):
    def __init__(self, light):
        self.light = light
    def execute(self):
        self.light.turn_on()
    def undo(self):
        self.light.turn_off()

class LightOffCommand(ICommand):
    def __init__(self, light):
        self.light = light
    def execute(self):
        self.light.turn_off()
    def undo(self):
        self.light.turn_on()

class DoorOpenCommand(ICommand):
    def __init__(self, door):
        self.door = door
    def execute(self):
        self.door.open()
    def undo(self):
        self.door.close()

class DoorCloseCommand(ICommand):
    def __init__(self, door):
        self.door = door
    def execute(self):
        self.door.close()
    def undo(self):
        self.door.open()

class TempIncreaseCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat
    def execute(self):
        self.thermostat.increase_temp()
    def undo(self):
        self.thermostat.decrease_temp()

class TempDecreaseCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat
    def execute(self):
        self.thermostat.decrease_temp()
    def undo(self):
        self.thermostat.increase_temp()

class TVOnCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv
    def execute(self):
        self.tv.turn_on()
    def undo(self):
        self.tv.turn_off()

class TVOffCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv
    def execute(self):
        self.tv.turn_off()
    def undo(self):
        self.tv.turn_on()


class RemoteControl:
    def __init__(self):
        self.history = []

    def execute_command(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if not self.history:
            print("Нет команд для отмены")
            return
        command = self.history.pop()
        command.undo()


if __name__ == "__main__":
    light = Light()
    door = Door()
    thermostat = Thermostat()
    tv = TV()

    remote = RemoteControl()

    remote.execute_command(LightOnCommand(light))
    remote.execute_command(DoorOpenCommand(door))
    remote.execute_command(TempIncreaseCommand(thermostat))
    remote.execute_command(TVOnCommand(tv))

    print("\n--- Отмена последних команд ---")
    remote.undo_last()
    remote.undo_last()
    remote.undo_last()
    remote.undo_last()
    remote.undo_last()
