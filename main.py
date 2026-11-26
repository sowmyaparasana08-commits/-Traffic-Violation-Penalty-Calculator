
"""
TRAFFIC VIOLATION PENALTY CALCULATOR

Processes multiple traffic violations based on:
1. Vehicle category
2. Offence type
3. Repeat-offence status
4. Predefined fine rules
5. Disqualification conditions

Note: All fine amounts and rules are illustrative
academic assumptions, not official legal penalties.
"""

# Fine rules: (First offence, Repeat offence)

fine_rules = {
    "Overspeeding": {
        "Two-wheeler": (1000, 2000),
        "Four-wheeler": (2000, 4000),
        "Heavy vehicle": (3000, 5000)
    },

    "No helmet": {
        "Two-wheeler": (500, 1000),
        "Four-wheeler": (0, 0),
        "Heavy vehicle": (0, 0)
    },

    "No seat belt": {
        "Two-wheeler": (0, 0),
        "Four-wheeler": (1000, 2000),
        "Heavy vehicle": (1000, 2000)
    },

    "Signal violation": {
        "Two-wheeler": (1000, 2000),
        "Four-wheeler": (1000, 2000),
        "Heavy vehicle": (2000, 3000)
    },

    "Driving without licence": {
        "Two-wheeler": (5000, 10000),
        "Four-wheeler": (5000, 10000),
        "Heavy vehicle": (5000, 10000)
    },

    "Drunk driving": {
        "Two-wheeler": (10000, 15000),
        "Four-wheeler": (10000, 15000),
        "Heavy vehicle": (15000, 20000)
    }
}

# Penalty points for each offence

penalty_points = {
    "Overspeeding": 2,
    "No helmet": 1,
    "No seat belt": 1,
    "Signal violation": 2,
    "Driving without licence": 5,
    "Drunk driving": 6
}

# Sample disqualification rules

disqualifying_offences = [
    "Drunk driving",
    "Driving without licence"
]

disqualification_limit = 10


def calculate_fine(vehicle, offence, repeat):
    """Calculate fine according to vehicle and offence."""

    first_fine, repeat_fine = fine_rules[offence][vehicle]

    if repeat:
        return repeat_fine
    else:
        return first_fine


def check_disqualification(violations, total_points):
    """Check sample disqualification conditions."""

    reasons = []

    for violation in violations:
        if violation["offence"] in disqualifying_offences:
            reason = violation["offence"]

            if reason not in reasons:
                reasons.append(reason)

    if total_points >= disqualification_limit:
        reasons.append("Penalty points reached 10 or more")

    return reasons


def display_summary(vehicle_number, vehicle, violations,
                    total_fine, total_points, reasons):

    print("\n" + "=" * 85)
    print("          TRAFFIC VIOLATION PENALTY STATEMENT")
    print("=" * 85)

    print("Vehicle Number   :", vehicle_number)
    print("Vehicle Category :", vehicle)

    print("-" * 85)

    print("{:<5}{:<29}{:<13}{:>14}{:>12}".format(
        "No.", "Offence", "Repeat", "Fine (Rs.)", "Points"
    ))

    print("-" * 85)

    for i, violation in enumerate(violations, start=1):

        repeat_status = "Yes" if violation["repeat"] else "No"

        print("{:<5}{:<29}{:<13}{:>14.2f}{:>12}".format(
            i,
            violation["offence"],
            repeat_status,
            violation["fine"],
            violation["points"]
        ))

    print("-" * 85)

    print("Total Violations     :", len(violations))
    print("Total Penalty Points :", total_points)
    print("TOTAL FINE           : Rs. {:,.2f}".format(total_fine))

    print("-" * 85)

    if reasons:
        print("DISQUALIFICATION STATUS: YES")
        print("Reason(s):")

        for reason in reasons:
            print("-", reason)

    else:
        print("DISQUALIFICATION STATUS: NO")
        print("No sample disqualification condition detected.")

    print("=" * 85)


def main():

    print("=" * 65)
    print("       TRAFFIC VIOLATION PENALTY CALCULATOR")
    print("=" * 65)

    print("\nVehicle Categories:")
    print("1. Two-wheeler")
    print("2. Four-wheeler")
    print("3. Heavy vehicle")

    vehicles = [
        "Two-wheeler",
        "Four-wheeler",
        "Heavy vehicle"
    ]

    while True:
        try:
            choice = int(input("\nSelect vehicle category: "))

            if 1 <= choice <= 3:
                vehicle = vehicles[choice - 1]
                break

            print("Invalid choice. Select 1, 2, or 3.")

        except ValueError:
            print("Enter a valid number.")

    vehicle_number = input("Enter vehicle number: ").strip()

    while vehicle_number == "":
        print("Vehicle number cannot be empty.")
        vehicle_number = input("Enter vehicle number: ").strip()

    while True:
        try:
            count = int(input("Enter number of violations: "))

            if count > 0:
                break

            print("Enter at least one violation.")

        except ValueError:
            print("Enter a valid whole number.")

    violations = []

    total_fine = 0
    total_points = 0

    offence_list = list(fine_rules.keys())

    for i in range(count):

        print("\nViolation", i + 1)

        print("\nOffence Types:")

        for j, offence in enumerate(offence_list, start=1):
            print(j, ".", offence)

        while True:
            try:
                offence_choice = int(input("Select offence: "))

                if 1 <= offence_choice <= len(offence_list):
                    break

                print("Invalid offence selection.")

            except ValueError:
                print("Enter a valid number.")

        offence = offence_list[offence_choice - 1]

        while True:
            repeat = input(
                "Is this a repeat offence? (Y/N): "
            ).strip().lower()

            if repeat in ["y", "yes"]:
                repeat = True
                break

            elif repeat in ["n", "no"]:
                repeat = False
                break

            else:
                print("Enter Y or N.")

        fine = calculate_fine(vehicle, offence, repeat)

        points = penalty_points[offence]

        total_fine += fine
        total_points += points

        violations.append({
            "offence": offence,
            "repeat": repeat,
            "fine": fine,
            "points": points
        })

        print("Fine: Rs.", fine)
        print("Penalty Points:", points)

    reasons = check_disqualification(
        violations, total_points
    )

    display_summary(
        vehicle_number,
        vehicle,
        violations,
        total_fine,
        total_points,
        reasons
    )

    print("\nConclusion:")
    print("All traffic violations have been processed.")
    print("Total penalty and disqualification status calculated.")


if __name__ == "__main__":
    main()
