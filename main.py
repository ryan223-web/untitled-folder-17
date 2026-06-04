class Vehicle:
    """Base class for vehicles."""

    def __init__(self, name: str, max_speed: int, mileage: int) -> None:
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

    def vehicle_info(self) -> str:
        return f"Vehicle: {self.name}, Speed: {self.max_speed} km/h, Mileage: {self.mileage} km"


class Bus(Vehicle):
    """Bus class that calculates total fare based on capacity and fare per passenger."""

    def __init__(self, name: str, max_speed: int, mileage: int, capacity: int, fare_per_passenger: float) -> None:
        super().__init__(name, max_speed, mileage)
        self.capacity = capacity
        self.fare_per_passenger = fare_per_passenger

    def get_total_fare(self) -> float:
        """Return the total fare for a full bus."""
        return self.capacity * self.fare_per_passenger


if __name__ == "__main__":
    city_bus = Bus(name="City Bus", max_speed=80, mileage=12000, capacity=50, fare_per_passenger=2.5)
    print(city_bus.vehicle_info())
    print(f"Total fare for a full bus: ${city_bus.get_total_fare():.2f}")
