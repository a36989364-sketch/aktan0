if not bookings:
    print("Брондордун тизмеси бош!")
    return bookingsbooking_id = input("Жокко чыгара турган брондун ID'син жазыңыз: ")
for booking in bookings:
    if str(booking.get("id")) == booking_id:
        bookings.remove(booking)
        print(f"Брон {booking_id} жокко чыгарылды!")
        return bookings

print("Мындай ID'деги брон табылган жок!")
return bookings
