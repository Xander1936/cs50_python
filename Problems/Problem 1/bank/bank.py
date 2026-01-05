answer = input("Greeting: ").strip()

# if answer == "Hello" or answer == "Hello, Newman":
#         print(f"$0")
# elif answer == "How you doing?" or answer == "How's it going?" or answer == "Hey":
#         print(f"$20")
# elif answer == "What's happening?" or answer == "What's up?":
#         print(f"$100")

match answer:
      case "Hello" | "Hello, Newman":
        print(f"$0")
      case "How you doing?" | "How's it going?" | "Hey":
        print(f"$20")
      case "What's happening?" | "What's up?":
        print(f"$100")
      case _:
        print(f"")
