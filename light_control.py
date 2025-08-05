state = "OFF"

def transition(event):
    global state
    if state == "OFF" and event == "motion":
        state = "ON"
    elif state == "ON" and event == "no_motion":
        state = "OFF"
    print(f"Light is {state}")

while True:
    cmd = input("Enter command (motion / no_motion / quit): ")
    if cmd == "quit":
        break
    transition(cmd)
