def find_distance(program):
    distance = 0
    pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    curr = "r"
    for waypoint in program:
        if pattern[curr] == pattern[waypoint]:
            diff = len(pattern)
        elif pattern[waypoint] > pattern[curr]:
            diff = pattern[waypoint] - pattern[curr]
        else:
            diff = len(pattern) - pattern[curr] + pattern[waypoint]
        curr = waypoint
        distance += diff
    return distance

def read_program():
    with open("../input.txt", "r") as file:
        program = file.read()
        return program

def main():
    program = read_program()
    distance = find_distance(program)
    print(f"Distance is {distance}")

main()
