from __future__ import annotations

from abc import ABC, abstractmethod


class Car(ABC):
    @abstractmethod
    def drive(self) -> str:
        pass


class Sedan(Car):
    def drive(self) -> str:
        return "Sedan: smooth city drive with high comfort."


class SUV(Car):
    def drive(self) -> str:
        return "SUV: stable drive across rough and long routes."


class Hatchback(Car):
    def drive(self) -> str:
        return "Hatchback: compact drive ideal for urban traffic."


class CarFactory(ABC):
    @abstractmethod
    def create_car(self) -> Car:
        pass

    def build_and_test(self) -> str:
        car = self.create_car()
        return car.drive()


class SedanFactory(CarFactory):
    def create_car(self) -> Car:
        return Sedan()


class SUVFactory(CarFactory):
    def create_car(self) -> Car:
        return SUV()


class HatchbackFactory(CarFactory):
    def create_car(self) -> Car:
        return Hatchback()


def run_demo() -> None:
    factories: list[CarFactory] = [SedanFactory(), SUVFactory(), HatchbackFactory()]

    for factory in factories:
        result = factory.build_and_test()
        print(result)


if __name__ == "__main__":
    run_demo()
