
from datetime import datetime

print("Basic Keylogger Project")
print("Recording started...")
print("Type 'exit' to stop recording.")

with open("log.txt", "a") as file:

    while True:

        key = input("Press a key or enter text: ")

        if key.lower() == "exit":
            print("Recording stopped.")
            break

        timestamp = datetime.now()

        record = str(timestamp) + " : " + key

        file.write(record + "\n")
        file.flush()

        print("Recorded:", key)

print("All records saved in log.txt")
