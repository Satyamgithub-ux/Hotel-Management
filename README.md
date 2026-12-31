The Continental Hotel: Hotel Management System

A menu-driven command-line application in Python for handling a hotel's front-desk tasks: booking rooms, ordering room service and food, generating bills and keeping records.

Features

- **Booking and Pre-Booking:** choose a room type, enter guest details and dates, and receive a Customer ID and room number. Both options currently work the same way.
- **Room information:** view the amenities of each room type.
- **Room service:** order beverages, meals and laundry.
- **Restaurant:** order from a 46-item menu with a running total.
- **Payment:** get an itemised bill, choose a payment method and leave a review. Payments are simulated; no money is processed.
- **Records:** view saved booking and payment records, or search the current session by mobile number.

Room tariff

| Room type     | Price per night |
|---------------|-----------------|
| Standard Non-AC | Rs. 3500 |
| Standard AC     | Rs. 4000 |
| 2 Bed Non-AC    | Rs. 4500 |
| 2 Bed AC        | Rs. 5000 |

Room service charges

| Service   | Price |
|-----------|-------|
| Water     | Rs. 55 |
| Americano | Rs. 145 |
| Espresso  | Rs. 100 |
| Breakfast | Rs. 3000 |
| Lunch     | Rs. 3600 |
| Dinner    | Rs. 4000 |
| Laundry (2 T-shirts and 3 trousers) | Rs. 215 |

Requirements

- Python 3.6 or later
- No external libraries (uses only `random` and `datetime`)

 How to run

```bash
git clone <your-repository-url>
cd <repository-folder>
python Main_program.py
```

On some systems, use `python3` instead of `python`.

Usage

```
1. Pre-Booking
2. Booking
3. Room info
4. Room Service
5. Restaurant
6. Payment
7. Records
8. Exit
```

A typical flow:

1. Book a room and note the Customer ID.
2. Optionally order room service or restaurant food.
3. Choose **Payment** and enter the Customer ID and phone number.
4. Confirm with `y` to see the bill.

Dates must be entered as `YYYY-MM-DD`, and the check-out date must be after the check-in date.

Files created by the program

| File | Contents |
|------|----------|
| `Records.txt` | Booking and payment records |
| `Review.txt`  | Guest reviews |

Both are created in the folder you run the program from. They can contain names, addresses and phone numbers, so do not commit them to a public repository. Add them to `.gitignore`:

```
Records.txt
Review.txt
```

Known limitations

- A booking that fails after room selection (for example, an invalid date) can cause later guests to be billed the wrong room rate.
- Room service and restaurant charges are matched by order of entry, not by Customer ID, so they can be billed to the wrong guest.
- Payment does not check that the phone number belongs to the entered Customer ID.
- Grand totals in Records can show against the wrong guest if payments are made out of booking order.
- The number of nights is entered separately and is not checked against the dates.
- Customer IDs and room numbers are random and may repeat.
- Bookings are held in memory, so payment and search only work for bookings made in the current session.

Future improvements

- Store each booking as a single record keyed by Customer ID.
- Use a database such as SQLite for permanent storage.
- Merge the duplicate booking functions.
- Calculate the number of nights from the dates.
- Add a graphical or web interface.

## Author

mm Satyam Gouda**
B.Tech CSE (AI & ML), SRM University, Sonepat
[LinkedIn](https://www.linkedin.com/in/omm-satyam-gouda-333851404/)
