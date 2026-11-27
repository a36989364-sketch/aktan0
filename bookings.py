def cancel_booking(bookings):
    if not bookings:
        print("Брондордун тизмеси бош!")
        return bookings
    booking_id = input("Жокко чыгара турган брондүн ID'син жазыңыз: ")
    for booking in bookings:
        if str(booking.get("id")) == booking_id:
            bookings.remove(booking)
            print(f"Бронь {booking_id} жокко чыгарылды!")
            return bookings
    print("Мындай ID'деги бронь табылган жок!")
    return bookings
