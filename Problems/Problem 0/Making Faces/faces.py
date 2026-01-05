def main():
    greetings = input("Choose to say 'Hello' or 'Goodbye': ")
    emojized = convert(greetings)
    print(f"{emojized}")

def convert(emoji):
    return emoji.replace(":)", "🙂").replace(":(", "☹")

main()