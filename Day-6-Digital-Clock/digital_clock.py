
# Day 6 - Digital Clock using Python

import time
from datetime import datetime

print("==============================")
print("       DIGITAL CLOCK")
print("==============================")
print("Press Ctrl + C to stop the clock.\n")

try:
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        print("Current Time:", current_time, end="\r", flush=True)

        time.sleep(1)

except KeyboardInterrupt:
    print("\n\nDigital Clock stopped!")
