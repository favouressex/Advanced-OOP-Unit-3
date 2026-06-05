# Factory Method Pattern for Car Manufacturing

This system applies the Factory Method Pattern to separate car creation from car usage. The goal is to let the main program create different car types without directly instantiating concrete classes such as Sedan, SUV, or Hatchback.

The design starts with an abstract `Car` class that defines the method `drive()`. This method represents behavior that every car must provide. Using an abstract type ensures consistency across all products while allowing each concrete class to define its own driving behavior.

Three concrete product classes implement the abstraction: `Sedan`, `SUV`, and `Hatchback`. Each class overrides `drive()` with a message that reflects its characteristics. This keeps product-specific behavior inside each car class and follows single-responsibility principles.

Object creation is handled through an abstract creator class called `CarFactory`. It declares the factory method `create_car()`, which returns a `Car`. This method is intentionally abstract so that subclasses can decide which concrete car to instantiate. The class also includes shared logic in `build_and_test()`, which creates a car and calls `drive()`.

Concrete factories (`SedanFactory`, `SUVFactory`, and `HatchbackFactory`) inherit from `CarFactory` and override `create_car()` to return the appropriate product type. For example, `SedanFactory` creates a `Sedan` object, while `SUVFactory` creates an `SUV`.

In the main program, client code works only with the `CarFactory` abstraction. A list of factory objects is created, and each factory is used to produce and drive its car through polymorphism. The client never depends on concrete car classes directly.

This pattern improves flexibility, maintainability, and scalability. If a new type like `ElectricSedan` is needed, a new product and matching factory can be added with minimal changes to existing client code. The architecture remains open for extension and closed for modification.