from models.vehicle import Vehicle

def main():
    car = Vehicle("Toyota", "Camry", 2020)
    car.accelerate(60)
    print(car)

if __name__ == "__main__":
    main()
