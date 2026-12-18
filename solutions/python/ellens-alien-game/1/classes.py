"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate.

    Attributes:
        (class) total_aliens_created (int): Total number of Alien instances.
        x_coordinate (int): Position on the x-axis.
        y_coordinate (int): Position on the y-axis.
        health (int): Number of health points.

    Methods:
        hit(): Decrement Alien health by one point.
        is_alive(): Return a boolean for if Alien is alive (if health is > 0).
        teleport(new_x_coordinate, new_y_coordinate): Move Alien object to new coordinates.
        collision_detection(other): Implementation TBD.

    """
    total_aliens_created = 0
    def __init__(self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        Alien.total_aliens_created += 1

    def hit(self):
        if self.health:
            self.health -= 1

    def is_alive(self):
        if self.health:
            return True
        return False

    def teleport(self, x_amount, y_amount):
        self.x_coordinate += x_amount
        self.y_coordinate += y_amount

    def collision_detection(self, *arg, **kwarg):
        pass

def new_aliens_collection(alien_start_positions):
    aliens = []
    for x_pos, y_pos in alien_start_positions:
        aliens.append(Alien(x_pos, y_pos))
    return aliens

#TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates

