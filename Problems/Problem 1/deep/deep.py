answer = input(f"What is the Answer to the Great Question of Life, the Universe, and Everything? ").strip()

if answer == "Forty Two":
        print("Yes")
elif answer == "forty-two":
        print("Yes")
elif answer == "forty two":
        print("Yes")
elif answer == "FoRty TwO":
        print("Yes")
elif answer == "fifty":
        print("No")
elif int(answer) == 42:
        print("Yes")
else:
        print("No")
