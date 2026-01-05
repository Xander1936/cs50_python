# Conditionals: 01:50:24 to 02:46:23
#Terminal: cd "2-Conditionals"
# Terminal: Code compare.py
# != means not equal to 

score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
elif score >= 70 and score < 80:
    print("Grade: C")
elif score >= 60 and score < 70:
    print("Grade: D")
else:
    print("Grade: F")