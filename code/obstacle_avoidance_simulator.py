#!/usr/bin/env python3
"""Robot simulator with obstacle detection, warning logs, and visualization."""

from dataclasses import dataclass, field
from time import sleep


DIRECTION_DELTA = {
    "forward": (0, 1),
    "backward": (0, -1),
    "left": (-1, 0),
    "right": (1, 0),
}


@dataclass
class RobotSimulator:
    name: str = "H1-Sim"
    x: int = 0
    y: int = 0
    battery: float = 100.0
    obstacle_pos: tuple[int, int] = (2, 3)
    path: list[tuple[int, int]] = field(default_factory=lambda: [(0, 0)])
    running: bool = True

    def boot(self):
        print(f"[INFO] {self.name} system booting...")
        print(f"[INFO] Obstacle position: {self.obstacle_pos}")
        self.render()

    def next_position(self, direction: str):
        dx, dy = DIRECTION_DELTA[direction]
        return self.x + dx, self.y + dy

    def detect_obstacle(self, next_pos):
        return next_pos == self.obstacle_pos

    def move(self, direction: str, steps: int):
        if direction not in DIRECTION_DELTA:
            print(f"[WARN] Unknown direction: {direction}")
            return

        for _ in range(steps):
            if not self.running:
                return

            next_pos = self.next_position(direction)
            if self.detect_obstacle(next_pos):
                print(
                    "[WARN] Obstacle detected at "
                    f"{next_pos}; emergency stop activated."
                )
                self.running = False
                self.render()
                return

            self.x, self.y = next_pos
            self.battery -= 2.0
            self.path.append((self.x, self.y))
            print(
                f"[MOVE] direction={direction:<8} "
                f"pose=({self.x:>2}, {self.y:>2}) "
                f"battery={self.battery:>5.1f}%"
            )
            self.render()
            sleep(0.1)

    def render(self, size: int = 6):
        print("[MAP]")
        for row in range(size, -1, -1):
            cells = []
            for col in range(0, size + 1):
                pos = (col, row)
                if pos == (self.x, self.y):
                    cells.append("R")
                elif pos == self.obstacle_pos:
                    cells.append("X")
                elif pos in self.path:
                    cells.append("*")
                else:
                    cells.append(".")
            print(" ".join(cells))
        print("legend: R=robot, X=obstacle, *=path\n")

    def report(self):
        state = "stopped" if not self.running else "finished"
        print(f"[INFO] Mission {state}. Final pose=({self.x}, {self.y})")


def main():
    simulator = RobotSimulator(obstacle_pos=(2, 3))
    simulator.boot()

    mission = [
        ("forward", 3),
        ("right", 3),
        ("forward", 2),
    ]

    for direction, steps in mission:
        simulator.move(direction, steps)

    simulator.report()


if __name__ == "__main__":
    main()
