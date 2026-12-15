from pathlib import Path

TRACK_PATTERN: str = "roygbv"


def read_input(input_path: Path) -> str:
    """Read the robot program (a single line of color letters)."""
    with open(file=input_path, mode="r") as f:
        content: str = f.readline().strip()
    return content


def step_distance(current_color: str, target_color: str) -> int:
    """Distance from a waypoint of current_color to the next waypoint of target_color.

    The track repeats every len(TRACK_PATTERN) waypoints, so a target of the same
    color is a full cycle away, never zero.
    """
    offset: int = TRACK_PATTERN.index(target_color) - TRACK_PATTERN.index(current_color)
    return offset % len(TRACK_PATTERN) or len(TRACK_PATTERN)


def total_distance(program: str) -> int:
    """Total distance the robot travels, starting at a red waypoint."""
    current_color: str = TRACK_PATTERN[0]
    total: int = 0
    for target_color in program:
        total += step_distance(current_color=current_color, target_color=target_color)
        current_color = target_color
    return total


def main() -> int:
    """Solve day 2 for the puzzle input."""
    input_path: Path = Path(__file__).parent / "day2_input.txt"
    program: str = read_input(input_path=input_path)
    return total_distance(program=program)


if __name__ == "__main__":
    print(main())
