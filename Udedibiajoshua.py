import random
import time

score = 0

print("🚀 Rocket Passes Us Game")
print("Press Enter to dodge incoming rockets!")

while True:
    wait_time = random.randint(2, 5)
    time.sleep(wait_time)

    print("\n🚀 A rocket is coming!")
    start = time.time()

    input("Press Enter quickly to dodge: ")

    reaction_time = time.time() - start

    if reaction_time < 1.5:
        score += 1
        print(f"You dodged it! Score: {score}")
    else:
        print("💥 The rocket hit you!")
        print(f"Final Score: {score}")
        break
