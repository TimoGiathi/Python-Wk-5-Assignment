from cars import Car
class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity):
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity
    
    def start_engine(self):
        return f"{self.make} {self.model} powers up silently."
    
    def info(self):
        base_info = super().info()
        return f"{base_info}, Battery Capacity: {self.battery_capacity} kWh"
