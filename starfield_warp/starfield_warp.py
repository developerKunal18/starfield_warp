import os
import random
import math
import time

def clear():
    os.system("cls" if os.name == "nt" else "clear")

WIDTH = 120
HEIGHT = 40
NUM_STARS = 200

class Star:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = random.uniform(-1, 1)
        self.y = random.uniform(-1, 1)
        self.z = random.uniform(0.1, 1)

    def update(self, speed):
        self.z -= speed
        if self.z <= 0:
            self.reset()

def project(star):
    factor = 50 / star.z
    x = int(WIDTH/2 + star.x * factor)
    y = int(HEIGHT/2 + star.y * factor)
    return x, y

def main():
    stars = [Star() for _ in range(NUM_STARS)]
    speed = 0.03

    while True:
        clear()
        frame = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]

        for star in stars:
            star.update(speed)
            x, y = project(star)

            if 0 <= x < WIDTH and 0 <= y < HEIGHT:
                char = "*" if star.z > 0.5 else "+"
                if star.z < 0.2:
                    char = "✦"  # bright star
                frame[y][x] = char

        for row in frame:
            print("".join(row))

        time.sleep(0.02)

if __name__ == "__main__":
    main()
