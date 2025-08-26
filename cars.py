class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def start_engine(self):
        return f"{self.make} {self.model} engine started."
    
    def info(self):
        return f"Make: {self.make}, Model: {self.model}, Year: {self.year}"

