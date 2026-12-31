import random
import datetime

a = []
Csn = []        
address = []    
PNo = []        
Csd = []        
Chi = []        
Cho = []        
ngh = []        
price = []      
room = []       
rn = []         
Rss = []        
Rst = []        
Rstt = []       
pymnt_mthd = [] 
ttl_amnt = []   
a = [Csn, address, Chi, Cho, room, ttl_amnt]  
def Home():

    while True:
        print("\n                                                    THE CONTINENTAL HOTEL                \n")
        print("\n                                                         WELCOMES YOU                         \n")
        print("\t\t1. Pre-Booking")
        print("\t\t2. Booking")
        print("\t\t3. Room info")
        print("\t\t4. Room Service")
        print("\t\t5. Restaurant")
        print("\t\t6. Payment")
        print("\t\t7. Records")
        print("\t\t8. Exit")

        try:
            ch = int(input("\nEnter Your Choice --> "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if   ch == 1:
            Pre_Booking()
        elif ch == 2:
            Booking()
        elif ch == 3:
            Room_info()
        elif ch == 4:
            Room_Service()
        elif ch == 5:
            Resturant()
        elif ch == 6:
            Payment()
        elif ch == 7:
            Records()
        elif ch == 8:
            Exit()
            break
        else:
            print("Invalid choice. Please enter between 1-7.")

def Pre_Booking():
    global Csn, address, PNo, Csd, Chi, Cho, ngh, price, room, rn

    x = datetime.datetime.now()
    print("\nDate/Time:", x.strftime("%Y-%m-%d %H:%M:%S"))

    print("\nSelect Room Type:")
    print("1. Standard Non-Ac --> Rs. 3500/-")
    print("2. Standard Ac --> Rs. 4000/-")
    print("3. 2 Bed Non-Ac --> Rs. 4500/-")
    print("4. 2 Bed Ac --> Rs. 5000/-")

    try:
        ch = int(input("Enter Your Choice --> "))
    except ValueError:
        print("Invalid input.")
        return

    room_type = ""
    cost = 0

    if ch == 1:
        room_type = "Standard Non-Ac"
        cost = 3500
    elif ch == 2:
        room_type = "Standard Ac"
        cost = 4000
    elif ch == 3:
        room_type = "2 Bed Non-Ac"
        cost = 4500
    elif ch == 4:
        room_type = "2 Bed Ac"
        cost = 5000
    else:
        print("Invalid choice. Please try again.")
        return

    room.append(room_type)
    price.append(cost)

    print("Room Type:", room_type)
    print("Price:", cost)

    Customer_Name = input("Enter Customer's Name --> ").strip()
    Customer_Address = input("Enter Customer's Address --> ").strip()
    try:
        Phone_No_input = input("Enter Customer's Phone Number --> ").strip()
        Phone_No = int(Phone_No_input)
        Night = int(input("Enter the number of nights the customer will stay --> ").strip())
    except ValueError:
        print("Invalid input for phone number or nights.")
        return

    if not Customer_Name or not Customer_Address or Phone_No_input == "" or Night <= 0:
        print("ERROR: Name, Address, Phone No. and Nights cannot be empty/invalid.")
        return

    Check_in = input("Enter Check-in Date (YYYY-MM-DD) --> ").strip()
    Check_out = input("Enter Check-out Date (YYYY-MM-DD) --> ").strip()

    try:
        checkin_date = datetime.datetime.strptime(Check_in, "%Y-%m-%d")
        checkout_date = datetime.datetime.strptime(Check_out, "%Y-%m-%d")

        if checkout_date <= checkin_date:
            print("ERROR: Check-out date must be after check-in date.")
            return
    except ValueError:
        print("ERROR: Invalid date format. Use YYYY-MM-DD.")
        return

    Csn.append(Customer_Name)
    address.append(Customer_Address)
    PNo.append(Phone_No)
    ngh.append(Night)
    Chi.append(Check_in)
    Cho.append(Check_out)

    Customer_id = random.randint(1000, 9999)
    Room_No = random.randint(100, 999)

    Csd.append(Customer_id)
    rn.append(Room_No)

    print("\nCustomer Details Recorded Successfully!")
    print(f"Customer ID: {Customer_id}")
    print(f"Room No: {Room_No}")
    print("Enjoy your stay at The Continental Hotel!")

    try:
        with open("Records.txt", "a") as f:
            f.write("\n--- Booking Record ---\n")
            f.write(f"Date/Time: {x.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Customer ID: {Customer_id}\n")
            f.write(f"Name: {Customer_Name}\n")
            f.write(f"Address: {Customer_Address}\n")
            f.write(f"Phone No: {Phone_No}\n")
            f.write(f"Room No: {Room_No}\n")
            f.write(f"Room Type: {room_type}\n")
            f.write(f"Check-In: {Check_in}\n")
            f.write(f"Check-Out: {Check_out}\n")
            f.write(f"Number of Nights: {Night}\n")
            f.write(f"Room Cost per Night: Rs.{cost}\n")
            f.write("------------------------------\n")
    except Exception as e:
        print("Warning: Could not write booking to Records.txt:", e)



def Booking():

    global Csn, address, PNo, Csd, Chi, Cho, ngh, price, room, rn

    x = datetime.datetime.now()
    print("\nDate/Time:", x.strftime("%Y-%m-%d %H:%M:%S"))

    print("\nSelect Room Type:")
    print("1. Standard Non-Ac --> Rs. 3500/-")
    print("2. Standard Ac --> Rs. 4000/-")
    print("3. 2 Bed Non-Ac --> Rs. 4500/-")
    print("4. 2 Bed Ac --> Rs. 5000/-")

    try:
        ch = int(input("Enter Your Choice --> "))
    except ValueError:
        print("Invalid input.")
        return

    room_type = ""
    cost = 0

    if ch == 1:
        room_type = "Standard Non-Ac"
        cost = 3500
    elif ch == 2:
        room_type = "Standard Ac"
        cost = 4000
    elif ch == 3:
        room_type = "2 Bed Non-Ac"
        cost = 4500
    elif ch == 4:
        room_type = "2 Bed Ac"
        cost = 5000
    else:
        print("Invalid choice. Please try again.")
        return

    room.append(room_type)
    price.append(cost)

    print("Room Type:", room_type)
    print("Price:", cost)

    Customer_Name = input("Enter Customer's Name --> ").strip()
    Customer_Address = input("Enter Customer's Address --> ").strip()
    try:
        Phone_No_input = input("Enter Customer's Phone Number --> ").strip()
        Phone_No = int(Phone_No_input)
        Night = int(input("Enter the number of nights the customer will stay --> ").strip())
    except ValueError:
        print("Invalid input for phone number or nights.")
        return

    if not Customer_Name or not Customer_Address or Phone_No_input == "" or Night <= 0:
        print("ERROR: Name, Address, Phone No. and Nights cannot be empty/invalid.")
        return

    Check_in = input("Enter Check-in Date (YYYY-MM-DD) --> ").strip()
    Check_out = input("Enter Check-out Date (YYYY-MM-DD) --> ").strip()

    try:
        checkin_date = datetime.datetime.strptime(Check_in, "%Y-%m-%d")
        checkout_date = datetime.datetime.strptime(Check_out, "%Y-%m-%d")

        if checkout_date <= checkin_date:
            print("ERROR: Check-out date must be after check-in date.")
            return
    except ValueError:
        print("ERROR: Invalid date format. Use YYYY-MM-DD.")
        return

    Csn.append(Customer_Name)
    address.append(Customer_Address)
    PNo.append(Phone_No)
    ngh.append(Night)
    Chi.append(Check_in)
    Cho.append(Check_out)

    Customer_id = random.randint(1000, 9999)
    Room_No = random.randint(100, 999)

    Csd.append(Customer_id)
    rn.append(Room_No)

    print("\nCustomer Details Recorded Successfully!")
    print(f"Customer ID: {Customer_id}")
    print(f"Room No: {Room_No}")
    print("Enjoy your stay at The Continental Hotel!")

    try:
        with open("Records.txt", "a") as f:
            f.write("\n--- Booking Record ---\n")
            f.write(f"Date/Time: {x.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Customer ID: {Customer_id}\n")
            f.write(f"Name: {Customer_Name}\n")
            f.write(f"Address: {Customer_Address}\n")
            f.write(f"Phone No: {Phone_No}\n")
            f.write(f"Room No: {Room_No}\n")
            f.write(f"Room Type: {room_type}\n")
            f.write(f"Check-In: {Check_in}\n")
            f.write(f"Check-Out: {Check_out}\n")
            f.write(f"Number of Nights: {Night}\n")
            f.write(f"Room Cost per Night: Rs.{cost}\n")
            f.write("------------------------------\n")
    except Exception as e:
        print("Warning: Could not write booking to Records.txt:", e)


def Room_info():

    print("    ---------- HOTEL ROOMS INFO ----------    ")
    print("")
    print("STANDARD NON-AC ROOM ")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed, Television, Telephone,")
    print("Double-Door Cupboard, 1 Coffee table with 2 sofa, Balcony and")
    print("an attached washroom with hot/cold water.\n")
    print("")
    print("STANDARD AC ROOM ")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed, Television, Telephone,")
    print("Double-Door Cupboard, 1 Coffee table with 2 sofa, Balcony and")
    print("an attached washroom with hot/cold water + Window/Split AC.\n")
    print("")
    print("2-Bed NON-AC ROOM ")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed + 1 Single Bed, Television,")
    print("Telephone, a Triple-Door Cupboard, 1 Coffee table with 2 sofa, 1")
    print("Side table, Balcony with an Accent table with 2 Chair and an")
    print("attached washroom with hot/cold water.\n")
    print("")
    print("2-Bed AC ROOM ")
    print("---------------------------------------------------------------")
    print("Room amenities include: 1 Double Bed + 1 Single Bed, Television,")
    print("Telephone, a Triple-Door Cupboard, 1 Coffee table with 2 sofa, ")
    print("1 Side table, Balcony with an Accent table with 2 Chair and an")
    print("attached washroom with hot/cold water + Window/Split AC.\n\n")
    print()

def Room_Service():

    Rs_total = 0
    try:
        a = int(input("Enter Customer id  --> "))
        b = int(input("Enter Customer Phone No. --> "))
    except ValueError:
        print("Invalid input for customer id or phone number.")
        return

    print("1. Water --> 55/-")
    print("2. Americano --> 145/- ")
    print("3. Espresso --> 100/-")
    print("4. Breakfast --> 3000/-")
    print("5. Lunch --> 3600/-")
    print("6. Dinner --> 4000/-")
    print("7. Laundry --> 215 (2 T-Shirt and 3 Trousers)")

    if a != 0 and b != 0:
        try:
            n = int(input("Enter the total number of times Room Service used =  "))
        except ValueError:
            print("Invalid number.")
            return

        for i in range(n):
            try:
                ch = int(input("Enter the Serial no. of the Service --> "))
            except ValueError:
                print("Invalid input.")
                continue

            if ch == 1:
                Rss.append("Water")
                Rs_total += 55
            elif ch == 2:
                Rss.append("Americano")
                Rs_total += 145
            elif ch == 3:
                Rss.append("Espresso")
                Rs_total += 100
            elif ch == 4:
                Rss.append("Breakfast")
                Rs_total += 3000
            elif ch == 5:
                Rss.append("Lunch")
                Rs_total += 3600
            elif ch == 6:
                Rss.append("Dinner")
                Rs_total += 4000
            elif ch == 7:
                Rss.append("Laundry")
                Rs_total += 215
            else:
                print("\n\t\tERROR: Invalid Service Serial No.\n")

        print("Total Room Service Bill --> Rs.", Rs_total)
        Rst.append(Rs_total)

    else:
        print("\n\t\tERROR: Customer Id and Phone Number cannot be empty.\n")


def Resturant():
    """
    Restaurant menu handling. This function prints a full menu and
    allows the user to choose dish serial numbers. Totals are stored in Rstt.
    Kept long intentionally (project-style).
    """
    Rsst_total = 0
    try:
        a = int(input("Enter Customer id --> "))
        b = int(input("Enter Customer's Phone No. --> "))
    except ValueError:
        print("Invalid input.")
        return

    if a != 0 and b != 0:
        print("\t\t\t\t\t\t\t\t-------------------------------------------------------------------------")
        print("\t\t\t\t\t\t\t\t                            THE CONTINENTAL HOTEL")
        print("\t\t\t\t\t\t\t\t-------------------------------------------------------------------------")
        print("\t\t\t\t\t\t\t\t                                  MENU CARD")
        print("\t\t\t\t\t\t\t\t-------------------------------------------------------------------------")
        print("\t\t\t\t\t\t\t\t BEVARAGES                              26 Dal Fry................ 140.00")
        print("\t\t\t\t\t\t\t\t----------------------------------      27 Dal Makhani............ 150.00")
        print("\t\t\t\t\t\t\t\t 1  Regular Tea............. 20.00      28 Dal Tadka.............. 150.00")
        print("\t\t\t\t\t\t\t\t 2  Masala Tea.............. 25.00")
        print("\t\t\t\t\t\t\t\t 3  Coffee.................. 25.00      ROTI")
        print("\t\t\t\t\t\t\t\t 4  Cold Drink.d............. 25.00     ----------------------------------")
        print("\t\t\t\t\t\t\t\t 5  Bread Butter............ 30.00      29 Plain Roti.............. 15.00")
        print("\t\t\t\t\t\t\t\t 6  Bread Jam............... 30.00      30 Butter Roti............. 15.00")
        print("\t\t\t\t\t\t\t\t 7  Veg. Sandwich........... 50.00      31 Tandoori Roti........... 20.00")
        print("\t\t\t\t\t\t\t\t 8  Veg. Toast Sandwich..... 50.00      32 Butter Naan............. 20.00")
        print("\t\t\t\t\t\t\t\t 9  Cheese Toast Sandwich... 70.00")
        print("\t\t\t\t\t\t\t\t 10 Grilled Sandwich........ 70.00      RICE")
        print("\t\t\t\t\t\t\t\t                                       ----------------------------------")
        print("\t\t\t\t\t\t\t\t SOUPS                                  33 Plain Rice.............. 90.00")
        print("\t\t\t\t\t\t\t\t----------------------------------      34 Jeera Rice.............. 90.00")
        print("\t\t\t\t\t\t\t\t 11 Tomato Soup............ 110.00      35 Veg Pulao.............. 110.00")
        print("\t\t\t\t\t\t\t\t 12 Hot & Sour............. 110.00      36 Peas Pulao............. 110.00")
        print("\t\t\t\t\t\t\t\t 13 Veg. Noodle Soup....... 110.00")
        print("\t\t\t\t\t\t\t\t 14 Sweet Corn............. 110.00      SOUTH INDIAN")
        print("\t\t\t\t\t\t\t\t 15 Veg. Munchow........... 110.00     ----------------------------------")
        print("\t\t\t\t\t\t\t\t                                        37 Plain Dosa............. 100.00")
        print("\t\t\t\t\t\t\t\t MAIN COURSE                            38 Onion Dosa............. 110.00")
        print("\t\t\t\t\t\t\t\t----------------------------------      39 Masala Dosa............ 130.00")
        print("\t\t\t\t\t\t\t\t 16 Shahi Paneer........... 110.00      40 Paneer Dosa............ 130.00")
        print("\t\t\t\t\t\t\t\t 17 Kadai Paneer........... 110.00      41 Rice Idli.............. 130.00")
        print("\t\t\t\t\t\t\t\t 18 Handi Paneer........... 120.00      42 Sambhar Vada........... 140.00")
        print("\t\t\t\t\t\t\t\t 19 Palak Paneer........... 120.00"                                       )
        print("\t\t\t\t\t\t\t\t 20 Chilli Paneer.......... 140.00      DESERT")
        print("\t\t\t\t\t\t\t\t 21 Matar Mushroom......... 140.00     ----------------------------------")
        print("\t\t\t\t\t\t\t\t 22 Mix Veg................ 140.00      43 Vanilla................. 60.00")
        print("\t\t\t\t\t\t\t\t 23 Jeera Aloo............. 140.00      44 Strawberry.............. 60.00")
        print("\t\t\t\t\t\t\t\t 24 Malai Kofta............ 140.00      45 Pineapple............... 60.00")
        print("\t\t\t\t\t\t\t\t 25 Aloo Matar............. 140.00      46 Butter Scotch........... 60.00")

        try:
            n = int(input("Enter the Number of Dishes -->  "))
        except ValueError:
            print("Invalid number.")
            return

        for i in range(n):
            try:
                ch = int(input("Enter the Serial no. of the Dish --> "))
            except ValueError:
                print("Invalid input.")
                continue

            if ch == 1 or ch == 31 or ch == 32:
                r = 20
                Rsst_total += r

            elif 2 <= ch <= 4:
                r = 25
                Rsst_total += r

            elif 5 <= ch <= 6:
                r = 30
                Rsst_total += r

            elif 7 <= ch <= 8:
                r = 50
                Rsst_total += r

            elif 9 <= ch <= 10:
                r = 70
                Rsst_total += r

            elif (11 <= ch <= 17) or ch == 35 or ch == 36 or ch == 38:
                r = 110
                Rsst_total += r

            elif 18 <= ch <= 19:
                r = 120
                Rsst_total += r

            elif (20 <= ch <= 26) or ch == 42:
                r = 140
                Rsst_total += r

            elif 27 <= ch <= 28:
                r = 150
                Rsst_total += r

            elif 29 <= ch <= 30:
                r = 15
                Rsst_total += r

            elif ch == 33 or ch == 34:
                r = 90
                Rsst_total += r

            elif ch == 37:
                r = 100
                Rsst_total += r

            elif 39 <= ch <= 41:
                r = 130
                Rsst_total += r

            elif 43 <= ch <= 46:
                r = 60
                Rsst_total += r

            else:
                print("\t\t\t\t\t\t\t\t\t\t", "ERROR", "\t\t\t\t\t\t\t\t\t\t\t\t")
                print("\t\t\t\t\t\t\t\t\t", "Invalid Dish Serial No.", "\t\t\t\t\t\t\t\t\t\t")

            print("Running Restaurant Total: Rs.", Rsst_total)

        Rstt.append(Rsst_total)
        print("Total Restaurant Bill --> Rs.", Rsst_total)

    else:
        print("\n\t\tERROR: Customer Id and Phone Number cannot be empty.\n")


def Payment():

    try:
        a = int(input("Enter Customer ID --> "))
        b = int(input("Enter Customer Phone Number --> "))
    except ValueError:
        print("Invalid input. Please enter valid numeric values.")
        return

    if not (price and ngh and a in Csd and b in PNo):
        print("Error: Booking not found for given details.")
        return

    index = Csd.index(a)  
    room_total = price[index] * ngh[index]
    room_service_total = Rst[index] if index < len(Rst) else 0
    restaurant_total = Rstt[index] if index < len(Rstt) else 0

    total_amount = room_total + room_service_total + restaurant_total

    if index >= len(ttl_amnt):
        ttl_amnt.append(total_amount)
    else:
        ttl_amnt[index] = total_amount

    print("\n\t      PAYMENT")
    print("\n  Total Amount --> Rs.", total_amount)

    print(" --------------------------------")
    print("  MODE OF PAYMENT")
    print("  1 - Credit/Debit Card")
    print("  2 - Paytm/PhonePe")
    print("  3 - Using UPI")
    print("  4 - Cash")
    try:
        ch = int(input(" Enter your choice --> "))
    except ValueError:
        print("Invalid payment option.")
        return

    pymnt_mthd.append(ch)

    print("\n                 PAYMENT IN THE NAME OF", Csn[index])
    print("\n               PAY FOR THE CONTINENTAL HOTEL        ")
    confirm = input("Enter 'y' to confirm payment --> ").strip().lower()

    if confirm == "y":
        print("\n\n --------------------------------")
        print("           THE CONTINENTAL HOTEL")
        print(" --------------------------------")
        print("              Bill")
        print(" --------------------------------")
        print("Customer ID        -->", Csd[index])
        print("Customer Room No   -->", rn[index])
        print("Name               -->", Csn[index])
        print("Mobile No.         -->", PNo[index])
        print("Address            -->", address[index])
        print("\nCheck-In           -->", Chi[index])
        print("Check-Out          -->", Cho[index])
        print("\nRoom Charge        --> Rs.", room_total)
        print("Room Service       --> Rs.", room_service_total)
        print("Restaurant         --> Rs.", restaurant_total)
        print("Total Amount       --> Rs.", total_amount)
        print("\n --------------------------------")
        print("           Payment Successful")
        print("    Thank You For Choosing The Continental Hotel")
        print("              Visit Again ")
        print(" --------------------------------\n")

        try:
            with open("Records.txt", "a") as f:
                f.write("\n--- Payment Record ---\n")
                f.write(f"Customer ID: {Csd[index]}\n")
                f.write(f"Name: {Csn[index]}\n")
                f.write(f"Mobile No: {PNo[index]}\n")
                f.write(f"Address: {address[index]}\n")
                f.write(f"Check-In: {Chi[index]}\n")
                f.write(f"Check-Out: {Cho[index]}\n")
                f.write(f"Room Charge: Rs.{room_total}\n")
                f.write(f"Room Service: Rs.{room_service_total}\n")
                f.write(f"Restaurant: Rs.{restaurant_total}\n")
                f.write(f"Total Amount Paid: Rs.{total_amount}\n")
                pay_method_text = {1: "Credit/Debit Card", 2: "Paytm/PhonePe", 3: "UPI", 4: "Cash"}.get(ch, str(ch))
                f.write(f"Payment Method: {pay_method_text}\n")
                f.write("Payment Status: Successful\n")
                f.write("==============================\n")
        except Exception as e:
            print("Warning: Could not write payment to Records.txt:", e)

        print("Review about your stay at The Continental Hotel")
        print("1. Write a Review ")
        print("2. Skip")
        try:
            review_choice = int(input("Enter your choice --> "))
        except ValueError:
            print("Invalid input.")
            return

        if review_choice == 1:
            def Review():
                try:
                    with open("Review.txt", "a") as f:
                        x = input("Enter your review --> ")
                        f.write(f"Review by {Csn[index]} (Customer ID {Csd[index]}): {x}\n")
                        print("Thank You for your Review")
                except Exception as e:
                    print("Warning: Could not write review to Review.txt:", e)
            Review()
        else:
            print("Thank You")
    else:
        print("Payment not completed. Try again.")


def Records():

    print("\nYou selected: Records")
    print("1. View all saved records from Records.txt")
    print("2. Search current in-memory records by mobile number")
    try:
        choice = int(input("Enter your choice --> "))
    except ValueError:
        print("Invalid input.")
        return

    if choice == 1:
        try:
            with open("Records.txt", "r") as f:
                content = f.read()
                if content.strip() == "":
                    print("\nNo records found in Records.txt.\n")
                else:
                    print("\n--- Saved Records (Records.txt) ---\n")
                    print(content)
                    print("\n--- End of Saved Records ---\n")
        except FileNotFoundError:
            print("\nRecords.txt not found. No previous records to display.\n")
        except Exception as e:
            print("Warning: Could not read Records.txt:", e)

    elif choice == 2:
        try:
            phone = int(input("Enter Mobile Number --> "))
            if phone in PNo:
                index = PNo.index(phone)
                print("\n** Hotel Records (In-Memory) **")
                print("Customer Name     -->", Csn[index])
                print("Customer Address  -->", address[index])
                print("Check-In Date     -->", Chi[index])
                print("Check-Out Date    -->", Cho[index])
                
                print("Room Type         -->", room[index])
                print("Grand Total       -->", ttl_amnt[index] if index < len(ttl_amnt) else "Payment not made yet.")
            else:
                print("Customer not found in current session.")
        except ValueError:
            print("Invalid input. Please enter a valid mobile number.")
    else:
        print("Invalid choice. Returning to main menu.")


def Exit():
    print("Thank you using our services")
if __name__ == "__main__":
    Home()

