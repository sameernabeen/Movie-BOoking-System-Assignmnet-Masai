# Theatre Booking System

CAPACITY = 350
remaining_seats = CAPACITY

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

while True:
    print(f"\nRemaining Seats: {remaining_seats}")
    tickets = int(input("Enter number of tickets (0 to exit): "))

    # Exit condition
    if tickets == 0:
        break

    # Validate ticket count (1-15 only)
    if tickets < 1 or tickets > 15:
        print("BOOKING REJECTED - You can book between 1 and 15 tickets only.")
        rejected_bookings += 1
        continue

    # Check seat availability
    if tickets > remaining_seats:
        print("BOOKING REJECTED - Not enough seats available.")
        rejected_bookings += 1
        continue

    # Age validation
    age_valid = True
    ages = []

    for i in range(tickets):
        age = int(input(f"Enter age for person {i+1}: "))
        ages.append(age)

        if age < 12:
            age_valid = False

    if not age_valid:
        print("BOOKING REJECTED - Age restriction (12+ only).")
        rejected_bookings += 1
        continue

    # If everything is valid
    print(f"BOOKING CONFIRMED - {tickets} tickets")
    total_bookings += 1
    tickets_sold += tickets
    remaining_seats -= tickets

    # Stop if theatre is full
    if remaining_seats == 0:
        print("\nTheatre is now FULL!")
        break


# Final Report
print("\n===== FINAL REPORT =====")
print(f"Total Bookings: {total_bookings}")
print(f"Total Tickets Sold: {tickets_sold}")
print(f"Rejected Bookings: {rejected_bookings}")
print(f"Remaining Seats: {remaining_seats}")
