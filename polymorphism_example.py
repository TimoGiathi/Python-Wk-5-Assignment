# Polymorphism Example: Animals with move()

class Dog:
    def move(self):
        print("Running")

class Fish:
    def move(self):
        print("Swimming")

class Bird:
    def move(self):
        print("Flying")

class Snake:
    def move(self):
        print("Slithering")

# Example usage
if __name__ == "__main__":
    dog = Dog()
    fish = Fish()
    bird = Bird()
    snake = Snake()
    
    # Call the move method on each animal
    dog.move()
    fish.move()
    bird.move()
    snake.move()
