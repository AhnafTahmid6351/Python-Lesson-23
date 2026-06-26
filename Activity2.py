class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
mercedes = vehicle(200, 547)
print("the max speed of the car is",mercedes.max_speed,"and the mileage is",mercedes.mileage)