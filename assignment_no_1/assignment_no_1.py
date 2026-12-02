tickets = [
    [101, "VIP", "Available"],
    [102, "VIP", "Available"],
    [103, "General", "Available"],
    [104, "General", "Available"],
    [105, "Premium", "Available"],
    [106, "Premium", "Available"],
    [107, "General", "Available"],
    [108, "VIP", "Available"],
    [109, "VIP", "Available"],
    [110, "VIP", "Available"],
    [111, "General", "Available"],
    [112, "General", "Available"],
    [113, "Premium", "Available"],
    [114, "Premium", "Available"],
    [115, "General", "Available"],
    [116, "VIP", "Available"],
    [117, "VIP", "Available"],
    [118, "VIP", "Available"],
    [119, "General", "Available"],
    [120, "General", "Available"],
    [121, "Premium", "Available"],
    [122, "Premium", "Available"],
    [123, "General", "Available"],
    [124, "VIP", "Available"],
    [125, "VIP", "Available"],
    [126, "VIP", "Available"],
    [127, "General", "Available"],
    [128, "General", "Available"],
    [129, "Premium", "Available"],
    [130, "Premium", "Available"],
    [131, "General", "Available"],
    [132, "VIP", "Available"],
    [133, "VIP", "Available"],
    [134, "VIP", "Available"],
    [135, "General", "Available"],
    [136, "General", "Available"],
    [137, "Premium", "Available"],
    [138, "Premium", "Available"],
    [139, "General", "Available"],
    [140, "VIP", "Available"],
    [141, "VIP", "Available"],
    [142, "VIP", "Available"],
    [143, "General", "Available"],
    [144, "General", "Available"],
    [145, "Premium", "Available"],
    [146, "Premium", "Available"],
    [147, "General", "Available"],
    [148, "VIP", "Available"],
    [149, "VIP", "Available"],
    [150, "VIP", "Available"]
]

def count_available_tickets():
    count = 0
    for ticket in tickets:
        if ticket[2] == "Available":
            count += 1
    print("Available Tickets:", count)        
    return count  


def display_all_tickets():
    print("\nSeat No   Seat Name   Status")
    print("-----------------------------")
    for ticket in tickets:
        print(ticket[0], "     ", ticket[1], "     ", ticket[2]) 


def book_ticket():

    available_count = count_available_tickets()
    if available_count == 0:
        print("Sorry! All tickets have been sold.")
        return

    how_many = input("How many tickets do you want to buy? ")
    if not how_many.isdigit():
        print("Invalid input. Please enter a valid number.")
        return
    how_many = int(how_many)

    if how_many <= 0:
        print("Please enter at least 1 ticket.")
        return


    if how_many > available_count:
        print("Sorry! Only", available_count, "tickets are available.")
        return

    book = 0
    while book < how_many:


        print("\n=================================")
        seat = input("Enter the seat number you want to book: ")

        if not seat.isdigit():
            print("Invalid input. Please enter a valid seat number.")
            continue

        seat = int(seat)
        found = False

        for ticket in tickets:
            if ticket[0] == seat:
                found = True

                if ticket[2] == "Available":
                    ticket[2] = "Sold"

                    print("\nTicket Booked Successfully!")
                    print("Seat Number:", ticket[0])
                    print("Seat Name:", ticket[1])
                    print("Status:", ticket[2])

                    book += 1
                    break

                else:
                    print("Sorry! This ticket has already been sold.")
                    

        if not found:
            print("Ticket not found. Please enter a valid seat number.")

def show_available_tickets():
    print("\nAvailable Tickets:")
    print("<----Seat No   Seat Name---->")
    print("-------------------------------")
    for ticket in tickets:
        if ticket[2] == "Available":
            print("Seat Number:", ticket[0], "| Seat Name:", ticket[1]) 

def show_sold_tickets():
    print("\nSold Tickets:")
    print("<----Seat No   Seat Name---->")
    print("-------------------------------")
    found_sold = False
    for ticket in tickets:
        if ticket[2] == "Sold":
            found_sold = True
            print("Seat Number:", ticket[0], "| Seat Name:", ticket[1])   
    if not found_sold:
        print("\n=================================")
        print("No tickets have been sold yet.")    

def remaining_tickets():
    total_tickets = len(tickets)
    available = 0
    sold = 0
    for ticket in tickets:
        if ticket[2] == "Available":
            available += 1
        elif ticket[2] == "Sold":
            sold += 1    

    percentage_sold = (sold / total_tickets) * 100        
            
    print("\nRemaining ticket calculation")
    print("---------------------------------")
    print("Total Tickets:", total_tickets)
    print("Sold Tickets:", sold)
    print("Available Tickets:", available)
    print("Percentage Sold:", percentage_sold, "%")



choice = ""

while choice != 6:
    print("\n=================================")
    print("     CRICKET TICKET SYSTEM")
    print("=================================")
    print("1. Display All Tickets")
    print("2. Book a Ticket")
    print("3. Display Available Tickets")
    print("4. Display Sold Tickets")
    print("5. Remaining Tickets")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice.isdigit():
        choice = int(choice)
    else:
        print("Invalid input. Please enter a number between 1 and 6.")
        continue    
        

    if choice == 1:
        display_all_tickets()
    elif choice == 2:
        book_ticket()
    elif choice == 3:
        show_available_tickets()  
    elif choice == 4:
        show_sold_tickets()       
    elif choice == 5:
        remaining_tickets()
    else:
        print("Thank you! for Wishting to use our system. Have a great day!")
        break           


