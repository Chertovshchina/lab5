from models.vehicle import Vehicle

def main():
    car1 = Vehicle("Toyota", "Camry", 2020)
    car2 = Vehicle("BMW", "X5", 2022)

    print("Авто 1:", car1.brand, car1.model, car1.year, "скорость:", car1._speed)
    print("Авто 2:", car2.brand, car2.model, car2.year, "скорость:", car2._speed)

    car1._speed = 60
    print("После изменения скорости car1:")
    print("Авто 1 скорость:", car1._speed)
    print("Авто 2 скорость:", car2._speed)

if __name__ == "__main__":
    main()
