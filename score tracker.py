# Score Tracker Program
scores = []

while True:
    score = input("Enter score (0-100) or 'done' to finish: ")
    print(score)
    if score == "done":
        break

    try:
        score = int(score)
    except ValueError:
        print("Please enter a valid number.")
        continue

    if score < 0 or score > 100:
        print("Score must be between 0 and 100.")
        continue

    scores.append(score)

# After the loop, display results
if scores:
    print("Minimum score:", min(scores))
    print("Maximum score:", max(scores))
    average = sum(scores) / len(scores)
    print(f"Average score: {average:.2f}")
    print("Sorted scores:", sorted(scores))
else:
    print("No scores were entered.")
