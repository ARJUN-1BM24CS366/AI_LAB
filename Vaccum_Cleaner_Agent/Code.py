import random

# Two-room world. Simple reflex agent: perceives (location, status).
def reflex_vacuum_agent(percept):
    location, status = percept
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"

def run(steps=10):
    world = {"A": random.choice(["Clean", "Dirty"]),
             "B": random.choice(["Clean", "Dirty"])}
    location = random.choice(["A", "B"])
    score = 0
    print("Initial state:", world, "| Agent at", location)
    print(f"{'Step':<5}{'Location':<10}{'Status':<8}{'Action':<7}{'World'}")
    for step in range(1, steps + 1):
        percept = (location, world[location])
        action = reflex_vacuum_agent(percept)
        print(f"{step:<5}{location:<10}{world[location]:<8}{action:<7}{world}")
        if action == "Suck":
            world[location] = "Clean"
            score += 10
        elif action == "Right":
            location = "B"; score -= 1
        elif action == "Left":
            location = "A"; score -= 1
        if all(v == "Clean" for v in world.values()):
            print("All rooms clean.")
    print("Final world:", world)
    print("Performance score:", score)

if __name__ == "__main__":
    run()