import time

my_time = input("Enter time in seconds: ")

for x in range(int(my_time), 0, -1):
    sec = x % 60
    minutes = (x // 60) % 60
    hours = (x // 3600) % 24
    if hours > 0:
        print(f"{hours:02}:{minutes:02}:{sec:02}")
    else:
        print(f"00:{minutes:02}:{sec:02}")
    time.sleep(1)
print("Time's up!")