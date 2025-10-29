import math

from planet_intel import PlanetIntel
from rover import Rover
from collections import deque

planet_1 = PlanetIntel.get_planet_1()
planet_2 = PlanetIntel.get_planet_2()
planet_3 = PlanetIntel.get_planet_3()

def createTestPlanet():
    rows = [
        "...w",
        "X.XX",
        "....",
        "H...",
        ".?.."
     ]
    return PlanetIntel.create_test_planet(rows)

def map_surface(planet):
    # Creates a rover on the planet_1 surface with an unlimited battery
    rover = Rover(planet, math.inf)
     # Maps (x, y) to terrain character
    discovered = {}
    visited = set()

    # Direction vectors for movement and backtracking
    directions = {
        'N': (0, -1),
        'S': (0, 1),
        'E': (1, 0),
        'W': (-1, 0)
    }

    reverse_dir = {
        'N': 'S',
        'S': 'N',
        'E': 'W',
        'W': 'E'
    }

    # BFS queue: stores (x, y, path_to_here)
    queue = deque()
    queue.append(((0, 0), []))  # Start at home base

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) in visited:
            continue

        # Move rover to this position
        for move in path:
            success, _ = rover.move(move)
            if not success:
                raise Exception(f"Movement: {move}")

        # Scan current tile
        terrain = rover.get_current_location()
        discovered[(x, y)] = terrain
        visited.add((x, y))

        '''
        Used AI to help with the movement loop and help backtracking (lines 59-72)
        Prompt: With the code (Code Above) could you help make a movement loop for the
        mapping
        '''
        # Explore neighbors
        for direction, (dx, dy) in directions.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) not in visited:
                success, msg = rover.move(direction)
                if success:
                    # We moved successfully — add neighbor to queue and backtrack
                    rover.move(reverse_dir[direction])
                    queue.append(((nx, ny), path + [direction]))

        # Backtrack to previous position
        for move in reversed(path):
            rover.move(reverse_dir[move])

    create_matrix(discovered)


def map_surface_with_battery_constraint(planet):
    rover = Rover(planet, 30)

    visited = set()
    discovered = {}

    # Movement vectors
    directions = {
        'N': (0, -1),
        'S': (0,  1),
        'E': (1,  0),
        'W': (-1, 0),
    }
    reverse = {
        'N': 'S',
        'S': 'N',
        'E': 'W',
        'W': 'E'
    }

    '''
    Used AI to check code for if code was right for BFS (lines 109-123)
    Prompt: Can use check if code is right for this process. (Used the map_surface code and part of prompt for map_surface_with_battery_constraint)
    '''
    # BFS queue holds ((x,y), path_from_home)
    queue = deque([((0, 0), [])])
    discovered[(0, 0)] = rover.get_current_location()
    visited.add((0, 0))

    while queue:
        (x, y), path = queue.popleft()

        # Move rover from home to (x,y) along `path`
        for move in path:
            success, msg = rover.move(move)
            if not success and msg == "Drained Battery":
                # Out of juice—build & print what we have
                queue.clear()
                break
        else:
            # Try every neighbor
            for d, (dx, dy) in directions.items():
                nx, ny = x + dx, y + dy
                if (nx, ny) in visited:
                    continue

                success, msg = rover.move(d)
                if success:
                    visited.add((nx, ny))
                    discovered[(nx, ny)] = rover.get_current_location()
                    # immediately backtrack
                    rover.move(reverse[d])
                    queue.append(((nx, ny), path + [d]))

        #Backtrack
        for move in reversed(path):
            rover.move(reverse[move])

    create_matrix(discovered)


'''
Function to make the matrix for both map_surface Functions.
Since both use the same same process
'''
def create_matrix(discovered):
    '''
    Used AI to help build the matrix for the data in map_surface. (Using it for this function I created)
    Prompt: Using the code (code above) could you help create a matrix for items
    '''
    min_x = min(x for x, y in discovered)
    max_x = max(x for x, y in discovered)
    min_y = min(y for x, y in discovered)
    max_y = max(y for x, y in discovered)

    width = max_x - min_x + 1
    height = max_y - min_y + 1
    matrix = [['X' for _ in range(width)] for _ in range(height)]

    for (x, y), val in discovered.items():
        matrix[y - min_y][x - min_x] = val

    for row in matrix:
        print(" ".join(row))

    return matrix

def test_custom_planet():
    terrain = [
        ['H', '.', '.', '.', '.'],
        ['.', 'w', 'X', '.', '.'],
        ['.', '.', '.', 'w', '.'],
        ['.', 'X', '.', '.', '.'],
        ['.', '.', '.', '.', 'H'],
    ]
    return PlanetIntel.create_test_planet(terrain)

if __name__ == "__main__":
    #map_surface(planet_2)
    #  test_planet = createTestPlanet()
    #  map_surface(test_planet)
    #map_surface_with_battery_constraint(PlanetIntel.get_planet_3())
    test_planet2 = test_custom_planet()
    map_surface_with_battery_constraint(test_planet2)

'''
Research Questions
1. Minimum battery life for Planet 1: 10%
   Minimum battery life for Planet 2: 24%
   Minimum battery life for Planet 3: 30%
'''