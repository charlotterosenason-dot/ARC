from voice import pushtotalk
import time

print("Hold the alt...")

while True:
    print("Listening:", pushtotalk.listening)
    time.sleep(1)