def find_diff(curr, target, pattern):
    if pattern[curr] == pattern[target]:
        diff = len(pattern)
    elif pattern[target] > pattern[curr]:
        diff = pattern[target] - pattern[curr]
    else:
        diff = len(pattern) - pattern[curr] + pattern[target]
    return diff

def recalculate_distance_mapping(curr, pattern):
    distance_mapping = {}
    for char in pattern:
        distance_mapping[char] = find_diff(curr, char, pattern)
    return distance_mapping

def find_distance_by_rearranging_program(program):
    distance = 0
    pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    curr = "r"

    program = list(program)
    while len(program) > 0:
        distance_mapping = recalculate_distance_mapping(curr, pattern)
        program = list(sorted(program, key=lambda x: distance_mapping[x], reverse=True))
        waypoint = program.pop(0)
        diff = find_diff(curr, waypoint, pattern)
        curr = waypoint
        distance += diff
    return distance

def read_program():
    with open("../input.txt", "r") as file:
        program = file.read()
        return program

def main():
    program = read_program()
    distance = find_distance_by_rearranging_program(program)
    print(f"Distance is {distance}")

main()
