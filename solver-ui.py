import tkinter as tk
from tkinter import ttk
from collections import deque

WEAPONS = ["", "Spear", "Sword", "Axe"]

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

class PuzzleSolverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weapon Rack Solver")
        self.root.resizable(False, False)

        main_frame = ttk.Frame(root, padding="12")
        main_frame.grid(row=0, column=0, sticky="nsew")

        # 4 Racks (columns) x 4 Slots (rows, top to bottom)
        self.slots = []
        for col in range(4):
            ttk.Label(main_frame, text=f"Rack {col + 1}", font=("Segoe UI", 10, "bold")).grid(
                row=0, column=col, padx=6, pady=(0, 6)
            )
            rack_vars = []
            for row in range(4):
                var = tk.StringVar(value="")
                combo = ttk.Combobox(
                    main_frame, textvariable=var, values=WEAPONS, state="readonly", width=10
                )
                combo.grid(row=row + 1, column=col, padx=6, pady=3)
                rack_vars.append(var)
            self.slots.append(rack_vars)

        # Action Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=5, column=0, columnspan=4, pady=12)

        ttk.Button(btn_frame, text="Solve Puzzle", command=self.run_solver).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear All", command=self.clear_all).pack(side="left", padx=5)

        # Output Area (Increased height from 12 to 22)
        self.output = tk.Text(
            main_frame,
            height=22,
            width=48,
            state="disabled",
            font=("Consolas", 10),
            cursor="arrow"
        )
        self.output.grid(row=6, column=0, columnspan=4)

        # Configure strikethrough styling and click binding for step lines
        self.output.tag_configure("completed", overstrike=True, foreground="#888888")
        self.output.tag_bind("step", "<Button-1>", self.toggle_step)
        self.output.tag_bind("step", "<Enter>", lambda e: self.output.config(cursor="hand2"))
        self.output.tag_bind("step", "<Leave>", lambda e: self.output.config(cursor="arrow"))

    def toggle_step(self, event):
        index = self.output.index(f"@{event.x},{event.y}")
        line_num = index.split(".")[0]
        line_start = f"{line_num}.0"
        line_end = f"{line_num}.end"

        if "completed" in self.output.tag_names(line_start):
            self.output.tag_remove("completed", line_start, line_end)
        else:
            self.output.tag_add("completed", line_start, line_end)

    def clear_all(self):
        for rack in self.slots:
            for var in rack:
                var.set("")
        self.set_output("")

    def set_output(self, text):
        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, text)
        self.output.config(state="disabled")

    def run_solver(self):
        racks = []
        for rack_vars in self.slots:
            # Collect non-empty slots from top to bottom
            rack = [var.get() for var in rack_vars if var.get()]
            racks.append(rack)

        solution = solve_rack_puzzle(racks)
        if solution is not None:
            if not solution:
                self.set_output("Already solved!")
            else:
                self.output.config(state="normal")
                self.output.delete("1.0", tk.END)
                self.output.insert(tk.END, f"Solved in {len(solution)} moves (click a step to cross off):\n\n")
                for i, move in enumerate(solution, 1):
                    self.output.insert(tk.END, f"{i}. {move}\n", "step")
                self.output.config(state="disabled")
        else:
            self.set_output("No solution found — click the east torch to reset!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PuzzleSolverApp(root)
    root.mainloop()
