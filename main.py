from models.vehicle import Vehicle

def main():
    car1 = Vehicle("Toyota", "Camry", 2020)
    car2 = Vehicle("BMW", "X5", 2022)

    car1.accelerate(50)
    print(car1.get_info())

    car1.brake(20)
    print(car1.get_info())

    car1.brake(100)
    print("После сильного торможения:", car1.get_info())

    car2.accelerate(80)
    print(car2.get_info())
    car2.stop()
    print("После остановки:", car2.get_info())

if __name__ == "__main__":
    main()
