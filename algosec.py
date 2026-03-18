import numpy as np
from scipy.optimize import linear_sum_assignment
def get_input():
    robots = []
    tasks = []
    n = int(input("Enter number of robots: "))
    m = int(input("Enter number of tasks: "))
    print("\nEnter robot details:")
    for i in range(n):
        name = input(f"Robot {i+1} name: ")
        capacity = int(input(f"Capacity of {name}: "))
        robots.append({"name": name, "capacity": capacity})
    print("\nEnter task details:")
    for i in range(m):
        name = input(f"Task {i+1} name: ")
        requirement = int(input(f"Requirement of {name}: "))
        tasks.append({"name": name, "requirement": requirement})
    print("\nEnter Cost Matrix (row-wise):")
    print(f"(Enter {m} values for each robot)")
    cost_matrix = []
    for i in range(n):
        row = list(map(int, input(f"Costs for {robots[i]['name']}: ").split()))
        if len(row) != m:
            print("Invalid input! Try again.")
            return get_input()
        cost_matrix.append(row)
    return robots, tasks, np.array(cost_matrix)
def display_data(robots, tasks, cost_matrix):
    print("\nRobots:")
    for r in robots:
        print(f"{r['name']} - Capacity: {r['capacity']}")
    print("\nTasks:")
    for t in tasks:
        print(f"{t['name']} - Requirement: {t['requirement']}")
    print("\nCost Matrix:")
    print(cost_matrix)
def allocate_tasks(robots, tasks, cost_matrix):
    n, m = cost_matrix.shape
    if n != m:
        size = max(n, m)
        new_matrix = np.full((size, size), 999)
        new_matrix[:n, :m] = cost_matrix
        cost_matrix = new_matrix
    row_ind, col_ind = linear_sum_assignment(cost_matrix)
    allocation = []
    total_cost = 0
    print("\nPossible Allocations Considered:")
    print("---------------------------------")
    for r, c in zip(row_ind, col_ind):
        if r < len(robots) and c < len(tasks):
            robot = robots[r]
            task = tasks[c]
            print(f"{robot['name']} -> {task['name']}")
            if robot["capacity"] >= task["requirement"]:
                cost = cost_matrix[r][c]
                allocation.append((robot["name"], task["name"], cost))
                total_cost += cost
            else:
                print(f"❌ Constraint violated: {robot['name']} cannot perform {task['name']}")
    return allocation, total_cost
def display_results(allocation, total_cost):
    print("\nFinal Optimal Allocation:")
    print("---------------------------------")
    for r, t, cost in allocation:
        print(f"{r} -> {t} (Cost: {cost})")
    print("\nTotal Minimum Cost:", total_cost)
    print("\nTime Complexity: O(n^3)")
def save_to_file(robots, tasks, cost_matrix, allocation, total_cost):
    with open("robot_task_allocation_output.txt", "w") as f:
        f.write("ROBOT TASK ALLOCATION OUTPUT\n\n")
        f.write("Robots:\n")
        for r in robots:
            f.write(f"{r['name']} - Capacity: {r['capacity']}\n")
        f.write("\nTasks:\n")
        for t in tasks:
            f.write(f"{t['name']} - Requirement: {t['requirement']}\n")
        f.write("\nCost Matrix:\n")
        f.write(str(cost_matrix) + "\n")
        f.write("\nFinal Allocation:\n")
        for r, t, cost in allocation:
            f.write(f"{r} -> {t} (Cost: {cost})\n")
        f.write(f"\nTotal Minimum Cost: {total_cost}\n")
        f.write("Time Complexity: O(n^3)\n")
    print("\n✅ Output saved to robot_task_allocation_output.txt")
def main():
    robots, tasks, cost_matrix = get_input()
    display_data(robots, tasks, cost_matrix)
    allocation, total_cost = allocate_tasks(robots, tasks, cost_matrix)
    display_results(allocation, total_cost)
    save_to_file(robots, tasks, cost_matrix, allocation, total_cost)
if __name__ == "__main__":
    main()