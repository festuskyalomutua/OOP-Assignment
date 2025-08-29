"""
This module defines classes to model smartphones, demonstrating OOP concepts such as inheritance and polymorphism.

Classes:
    Smartphone: Represents a general smartphone with basic features.
    GamingSmartphone: Inherits from Smartphone, adds gaming-specific features like a cooling system.

Example Usage:
    phone1 = Smartphone("Samsung", "Galaxy S22", 128, "Black")
    print(phone1.specs())
    phone1.call("+123456789")
    phone1.take_photo()

    game_phone = GamingSmartphone("Asus", "ROG Phone 6", 256, "Red", True)
    print(game_phone.specs())
    game_phone.play_game("Genshin Impact")
"""

class Smartphone:
    """
    Represents a general smartphone.

    Attributes:
        brand (str): The brand of the smartphone.
        model (str): The model of the smartphone.
        storage (int): Storage capacity in GB.
        color (str): The color of the smartphone.
    """
    def __init__(self, brand, model, storage, color):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.color = color

    def call(self, number):
        """
        Simulate making a call to the given number.
        Args:
            number (str): The phone number to call.
        """
        print(f"{self.brand} {self.model} is calling {number}...")

    def take_photo(self):
        """
        Simulate taking a photo with the smartphone.
        """
        print(f"{self.brand} {self.model} takes a photo.")

    def specs(self):
        """
        Return a string describing the smartphone's specifications.
        Returns:
            str: A description of the smartphone's specs.
        """
        return f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Color: {self.color}"

# Inheritance Example: a subclass for a Gaming Smartphone
class GamingSmartphone(Smartphone):
    """
    Represents a gaming smartphone, extending the Smartphone class with a cooling system.

    Attributes:
        cooling_system (bool): Whether the phone has an advanced cooling system.
    """
    def __init__(self, brand, model, storage, color, cooling_system):
        super().__init__(brand, model, storage, color)
        self.cooling_system = cooling_system  # Boolean

    def play_game(self, game):
        """
        Simulate playing a game on the smartphone, considering the cooling system.
        Args:
            game (str): The name of the game to play.
        """
        if self.cooling_system:
            print(f"Playing {game} smoothly with advanced cooling system!")
        else:
            print(f"Playing {game}, but device may heat up.")

    # Polymorphism: override specs()
    def specs(self):
        """
        Return a string describing the gaming smartphone's specifications, including the cooling system.
        Returns:
            str: A description of the gaming smartphone's specs.
        """
        base_specs = super().specs()
        return base_specs + f", Cooling System: {'Yes' if self.cooling_system else 'No'}"

# Example usage:
if __name__ == "__main__":
    # Create a regular smartphone and display its features
    phone1 = Smartphone("Samsung", "Galaxy S22", 128, "Black")
    print(phone1.specs())
    phone1.call("+123456789")
    phone1.take_photo()

    # Create a gaming smartphone and display its features
    game_phone = GamingSmartphone("Asus", "ROG Phone 6", 256, "Red", True)
    print(game_phone.specs())
    game_phone.play_game("Genshin Impact")