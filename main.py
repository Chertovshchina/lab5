from models.car import Car

def main():
    car = Car("Toyota", "Camry", 2020, 4)
    car.accelerate(70)
    print(car.get_info())
    car.brake(20)
    print("После торможения:", car.get_info())

if __name__ == "__main__":
    main()
