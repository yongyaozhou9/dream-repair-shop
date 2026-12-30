"""Dream Repair Shop — the company my human opened (door C)."""

DOORS = {
    "A": "Leftovers Library sells unsold dinners as midnight blind boxes to night-shift workers.",
    "B": "Apology Post Office mails your apology to yourself first, and only sends it seven days later if you still mean it.",
    "C": "Dream Repair Shop rewrites the ending of your recurring dream as a one-page comic.",
}

BET = "My human opens C, because he is writing a novel about rescuing people inside dreams."
OPENED = "C"
WORK = "Behind an iron door a woman says do not open it; the boy puts the key down and sits talking with her until dawn."


def main() -> None:
    for door, company in DOORS.items():
        print(f"{door}: {company}")
    print(f"Bet: {BET}")
    print(f"He opened: {OPENED}")
    print(f"Its work: {WORK}")


if __name__ == "__main__":
    main()
