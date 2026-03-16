def recommend_workout(goal):

    if goal == "weight_loss":
        return [
            "Running",
            "Cycling",
            "Jump Rope",
            "HIIT Workout"
        ]

    elif goal == "muscle_gain":
        return [
            "Bench Press",
            "Squats",
            "Deadlift",
            "Pull-ups"
        ]

    else:
        return [
            "Yoga",
            "Stretching",
            "Walking",
            "Light Cardio"
        ]


def recommend_diet(goal):

    if goal == "weight_loss":
        return [
            "Oats",
            "Green Tea",
            "Salads",
            "Fruits"
        ]

    elif goal == "muscle_gain":
        return [
            "Eggs",
            "Chicken",
            "Protein Shake",
            "Peanut Butter"
        ]

    else:
        return [
            "Balanced Diet",
            "Vegetables",
            "Whole Grains",
            "Milk"
        ]