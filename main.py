#Airport Management System 

flights = []
bookings = []

def add_flight():
    print("\n--- Add Flight ---")
    flight_no = input("Enter Flight Number: ")
    airline = input("Enter Airline Name: ")
    source = input("Enter Source City: ")
    destination = input("Enter Destination City: ")
    time = input("Enter Departure Time: ")
    
    flight = {
        "Flight No": flight_no,
        "Airline": airline,
        "Source": source,
        "Destination": destination,
        "Time": time
    }
    flights.append(flight)
    print("✅ Flight added successfully!")

def view_flights():
    print("\n--- All Flights ---")
    if not flights:
        print("No flights available.")
    else:
        for f in flights:
            print(f"\nFlight No: {f['Flight No']}")
            print(f"Airline: {f['Airline']}")
            print(f"From: {f['Source']} : To: {f['Destination']}")
            print(f"Departure: {f['Time']}")
            print("-" * 30)

def search_flight():
    print("\n--- Search Flight ---")
    fno = input("Enter Flight Number: ")
    for f in flights:
        if f["Flight No"] == fno:
            print(f"\nFlight Found!\nAirline: {f['Airline']}")
            print(f"From {f['Source']} : To {f['Destination']}")
            print(f"Departure Time: {f['Time']}")
            return
    print("❌ Flight not found!")

def book_ticket():
    print("\n--- Book Ticket ---")
    fno = input("Enter Flight Number: ")
    for f in flights:
        if f["Flight No"] == fno:
            name = input("Enter Passenger Name: ")
            seat = input("Enter Seat Number: ")
            booking = {"Passenger": name, "Flight": fno, "Seat": seat}
            bookings.append(booking)
            print(f"🎫 Ticket booked successfully for {name}!")
            return
    print("❌ Flight not found! Booking failed.")

def view_bookings():
    print("\n--- All Bookings ---")
    if not bookings:
        print("No bookings yet.")
    else:
        for b in bookings:
            print(f"Passenger: {b['Passenger']} | Flight: {b['Flight']} | Seat: {b['Seat']}")

while True:
    print("\n====== AIRPORT MANAGEMENT SYSTEM======")
    print("1. Add Flight")
    print("2. View Flights")
    print("3. Search Flight")
    print("4. Book Ticket")
    print("5. View Bookings")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_flight()
    elif choice == '2':
        view_flights()
    elif choice == '3':
        search_flight()
    elif choice == '4':
        book_ticket()
    elif choice == '5':
        view_bookings()
    elif choice == '6':
        print("👋 Exiting... Have a safe Journey!")
        break
    else:
        print("❌ Invalid choice! Try again.")