print("Welcome to ShifAI Chat Buddy")
print("Type 'exit' to stop")

while True:
    message = input("\nYou: ").lower()

    if message == "exit":
        print("ShifAI: Stay strong. See you next workout!")
        break

    elif "tired" in message:
        print("ShifAI: It is okay. Do a light 10-minute workout today.")

    elif "diet" in message:
        print("ShifAI: Eat balanced meals with protein, vegetables, and enough water.")

    elif "motivate" in message or "motivation" in message:
        print("ShifAI: You are stronger than yesterday. Keep going!")

    elif "workout" in message:
        print("ShifAI: Start with warm-up, then continue with your selected exercise.")

    else:
        print("ShifAI: I am here to guide your fitness journey.")