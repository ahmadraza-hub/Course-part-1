# import time
# import winsound  # For beep sound on Windows

# def beep():
#     duration = 500  # milliseconds
#     freq = 500    # Hz
#     winsound.Beep(freq, duration)

# countdown_time = int(input("Enter countdown time in seconds: "))
# time.sleep(countdown_time)  # Wait for the entire countdown
# print("Time's up!")
# beep()  # Play beep sound when time



import time
import winsound  # For beep sound on Windows

def beep():
    duration = 500  # milliseconds
    freq = 500    # Hz
    winsound.Beep(freq, duration)

countdown_time = int(input("Enter countdown time in seconds: "))
print("Countdown started:")
while countdown_time > 0:
    print(f"\rTime left: {countdown_time} seconds", end="")
    time.sleep(1)
    countdown_time -= 1
print("\nTime's up!")
beep()