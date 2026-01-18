import random

def roll_dice():
    dice_faces = {
        1: [
            "+-----+",
            "|     |",
            "|  *  |",
            "|     |",
            "+-----+"
        ],
        2: [
            "+-----+",
            "| *   |",
            "|     |",
            "|   * |",
            "+-----+"
        ],
        3: [
            "+-----+",
            "| *   |",
            "|  *  |",
            "|   * |",
            "+-----+"
        ],
        4: [
            "+-----+",
            "| * * |",
            "|     |",
            "| * * |",
            "+-----+"
        ],
        5: [
            "+-----+",
            "| * * |",
            "|  *  |",
            "| * * |",
            "+-----+"
        ],
        6: [
            "+-----+",
            "| * * |",
            "| * * |",
            "| * * |",
            "+-----+"
        ]
    }

    return random.randint(1, 6), dice_faces


while True:
    number, faces = roll_dice()
    print("\nYou rolled:", number)

    for line in faces[number]:
        print(line)

    choice = input("\nRoll again? (y/n): ").lower()
    if choice != 'y':
        print("Thanks for playing 🎲")
        break
