from models.vehicle import Vehicle


class ElectricCar(Vehicle):
    def __init__(self, brand, model, year, battery_capacity, charge_level):
        super().__init__(brand, model, year)
        self.battery_capacity = battery_capacity
        self.charge_level = charge_level

    def get_info(self):
        return (
            f"{super().get_info()}, "
            f"батарея: {self.battery_capacity} кВт·ч, "
            f"заряд: {self.charge_level}%"
        )

    def move(self):
        return (
            f"Электромобиль {self.brand} {self.model} бесшумно едет "
            f"со скоростью {self.speed} км/ч (заряд {self.charge_level}%)"
        )
