from models.vehicle import Vehicle

def main():
    car = Vehicle("Toyota", "Camry", 2020)

    car.speed = 60
    print("Текущая скорость через property:", car.speed)

    car.accelerate(25)
    print(car.get_info())

    try:
        car.speed = -15
    except ValueError as error:
        print("Ошибка при установке скорости:", error)

if __name__ == "__main__":
    main()
