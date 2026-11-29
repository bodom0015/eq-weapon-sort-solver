import csv
import sys
from collections import deque

def load_racks_from_csv(filepath):
    racks = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            cleaned_rack = [item.strip() for item in row if item.strip()]
            racks.append(cleaned_rack)
            
    while len(racks) < 4:
        racks.append([])
    return racks[:4]

def solve_rack_puzzle(initial_racks):
    start_state = tuple(tuple(rack) for rack in initial_racks)
    
    def is_solved(state):
        seen_types = set()
        for rack in state:
            if not rack:
                continue
            if len(set(rack)) > 1:
                return False
            weapon_type = rack[0]
            if weapon_type in seen_types:
                return False
            seen_types.add(weapon_type)
        return True

    queue = deque([(start_state, [])])
    visited = {start_state}

    while queue:
        current_state, path = queue.popleft()
        
        if is_solved(current_state):
            return path

        for i in range(4):
            if not current_state[i]:
                continue
            
            weapon = current_state[i][-1]
            
            for j in range(4):
                if i == j or len(current_state[j]) >= 4:
                    continue
                
                if not current_state[j] or current_state[j][-1] == weapon:
                    next_state_list = [list(r) for r in current_state]
                    next_state_list[i].pop()
                    next_state_list[j].append(weapon)
                    next_state = tuple(tuple(r) for r in next_state_list)
                    
                    if next_state not in visited:
                        visited.add(next_state)
                        move = f"Move {weapon}: Rack {i+1} -> Rack {j+1}"
                        queue.append((next_state, path + [move]))
                        
    return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python solver.py <path_to_csv>")
        sys.exit(1)

    csv_path = sys.argv[1]
    racks = load_racks_from_csv(csv_path)
    print("Loaded Racks:", racks)

    solution = solve_rack_puzzle(racks)
    if solution:
        print(f"\nSolved in {len(solution)} moves:")
        for step, move in enumerate(solution, 1):
            print(f"{step}. {move}")
    else:
        print("\nNo solution found — click the east torch to reset!")

