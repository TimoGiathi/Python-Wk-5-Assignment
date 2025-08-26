from cars import Car
from electric_car import ElectricCar
if __name__ == "__main__":
    car = Car("Toyota", "Corolla", 2020)
    electric_car = ElectricCar("Tesla", "Model 3", 2022, 75)
    
    print(car.info())
    print(car.start_engine())
    print(electric_car.info())
    print(electric_car.start_engine())