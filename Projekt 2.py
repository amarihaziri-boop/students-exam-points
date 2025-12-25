score = input("Shkruaj pikët e provimit (0-100): ")

if not score.isdigit():
    print("Duhet me shkru numër.")
else:
    score = int(score)

    if score < 50:
        print("Nota: 5 (Fail)")
    elif score < 65:
        print("Nota: 6")
    elif score < 80:
        print("Nota: 7")
    elif score < 90:
        print("Nota: 8")
    else:
        print("Nota: 9-10 (Excellent)")

