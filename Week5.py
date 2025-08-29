class Smartphone:
    def __init__(self, brand, model, storage):
     
        self.brand = brand
        self.model = model
        self.storage = storage
        self._battery = 100  

    # method to display
    def display_info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage. Battery: {self._battery}%")

    # method to use an app
    def use_app(self, app_name, battery_usage):
        if self._battery >= battery_usage:
            self._battery -= battery_usage
            print(f"Using {app_name}... Battery left: {self._battery}%.")
        else:
            print("Battery too low!")

    # method to charge
    def charge(self, amount):
        self._battery = min(100, self._battery + amount)
        print(f"Charging... Battery is now {self._battery}%.")

    # getter 
    def get_battery(self):
        return self._battery


# Inheritance Example: GamingPhone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    # override display_info
    def display_info(self):
        print(f"{self.brand} {self.model} [Gaming Edition] | GPU: {self.gpu} | {self.storage}GB | Battery: {self._battery}%")

    def game_mode(self):
        if self._battery > 10:
            self._battery -= 10
            print(f"Game Mode ON! Extra performance enabled. Battery now {self._battery}%.")
        else:
            print("Battery too low for gaming!")


# === Activity 2: Polymorphism Challenge ===
class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling")

        

# === DEMO ===
if __name__ == "__main__":
    print("=== Activity 1: Smartphone Classes ===")
    phone1 = Smartphone("Samsung", "S23", 256)
    phone1.display_info()
    phone1.use_app("YouTube", 15)
    phone1.charge(10)
    print(f"Battery (read via method): {phone1.get_battery()}%\n")

    gaming_phone = GamingPhone("Asus", "ROG 7", 512, "Adreno 740")
    gaming_phone.display_info()
    gaming_phone.game_mode()
    gaming_phone.use_app("PUBG Mobile", 30)
    gaming_phone.display_info()

    print("\n=== Activity 2: Polymorphism with Vehicles ===")
    vehicles = [Car(), Plane(), Boat(), Bicycle()]
    for v in vehicles:
        v.move()

    print("\nAll demos complete!")
    