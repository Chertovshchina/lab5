from models.vehicle import Vehicle
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

def main():
    car = Car("Toyota", "Camry", 2020, 4)
    truck = Truck("Volvo", "FH16", 2019, 20)
    moto = Motorcycle("Yamaha", "MT-07", 2021, False)

    car.accelerate(60)
    truck.accelerate(50)
    moto.accelerate(90)

    print(car.move())
    print(truck.move())
    print(moto.move())

    try:
        v = Vehicle("Test", "Model", 2023)
    except TypeError as error:
        print("Ошибка создания абстрактного класса:", error)

if __name__ == "__main__":
    main()
