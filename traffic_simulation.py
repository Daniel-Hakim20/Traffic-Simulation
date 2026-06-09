import time

light = "GREEN"

cars = [0, 0, 0]  # 3 cars, each number = position

for tick in range(20):
    print("\nTick:", tick)

    # change light every 5 ticks
    if tick % 5 == 0 and tick != 0:
        light = "RED" if light == "GREEN" else "GREEN"

    print("Traffic Light:", light)

    # move cars or stop them
    for i in range(len(cars)):
        if light == "GREEN":
            cars[i] += 1  # car moves forward
            status = "moving"
        else:
            status = "stopped"

        print(f"Car {i+1}: Position {cars[i]} ({status})")

    time.sleep(1)
