import streamlit as st
import pandas as pd
import os
import json
from datetime import date
#------------------------------
# Page Config
#------------------------------
st.set_page_config(
    page_title="Hotel Management System",
    layout="wide"
)

# -----------------------------
# Find Hotel Room
# -----------------------------
def find_room(room_no):
    for hotel in hotels:
        if hotel.Room_no == room_no:
            return hotel
    return None


# -----------------------------
# Hotel Class
# -----------------------------
class Hotel:
    def __init__(self,
                 Room_no, 
                 Guest_name,
                 Room_type,
                 Price_per_night,
                 Status,
                 Phone,
                 Address,
                 ID_Proof, 
                 check_in,
                 check_out
                 ):

        self.Room_no = Room_no
        self.Guest_name = Guest_name
        self.Room_type = Room_type
        self.Price_per_night = Price_per_night
        self.Status = Status
        self.Phone = Phone
        self.Address = Address
        self.ID_Proof = ID_Proof
        self.check_in = check_in
        self.check_out = check_out


# -----------------------------
# JSON File
# -----------------------------
File_name = "Hotels.json"


def load_details():
    if os.path.exists(File_name):
        try:
            with open(File_name, "r", encoding="utf-8") as file:
                data = json.load(file)

            return [
                Hotel(
                    hotel["Room_no"],
                    hotel["Guest_name"],
                    hotel["Room_type"],
                    hotel["Price_per_night"],
                    hotel["Status"],
                    hotel["Phone"],
                    hotel["Address"],
                    hotel["ID_Proof"],
                    hotel["Check_in_time"],
                    hotel["Check_out_time"]
                )
                for hotel in data
            ]

        except (json.JSONDecodeError, FileNotFoundError, KeyError):
            return []

    return []


# -----------------------------
# Save Data
# -----------------------------
def save_data():
    data = []

    for hotel in hotels:
        data.append(
            {
                "Room_no": hotel.Room_no,
                "Guest_name": hotel.Guest_name,
                "Room_type": hotel.Room_type,
                "Status": hotel.Status,
                "Phone": hotel.Phone,
                "Address": hotel.Address,
                "ID_Proof": hotel.ID_Proof,
                "Price_per_night": hotel.Price_per_night,
                "Check_in_time": hotel.check_in,
                "Check_out_time": hotel.check_out
            }
        )

    with open(File_name, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# -----------------------------
# Session State
# -----------------------------
if "hotels" not in st.session_state:
    st.session_state.hotels = load_details()

hotels = st.session_state.hotels


# -----------------------------
# Title
# -----------------------------
st.title(" Hotel Management System")


# -----------------------------
# Sidebar
# -----------------------------
menu = st.sidebar.selectbox(
    "Choose Options",
    [
        "Dashboard",
        "Add Rooms Info",
        "View Hotels",
        "Book a room",
        "Check in guest",
        "Check out guest",
        "Search Guest Records",
        "Update Booking",
        "Delete Booking",
        "Generate Bills"
    ]
)


# -----------------------------
# Dashboard
# -----------------------------
if menu == "Dashboard":

    total_rooms = len(hotels)

    available_rooms = sum(
        1 for hotel in hotels if hotel.Status == "Available"
    )

    booked_rooms = sum(
        1 for hotel in hotels if hotel.Status == "Booked"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rooms", total_rooms)
    col2.metric("Available Rooms", available_rooms)
    col3.metric("Booked Rooms", booked_rooms)

    st.info("Use the sidebar to manage hotel rooms.")


# -----------------------------
# Add Rooms
# -----------------------------
elif menu == "Add Rooms Info":

    st.subheader("Add Rooms")

    room_no = st.number_input(
        "Room Number",
        min_value=1,
        step=1
    )

    room_type = st.selectbox(
        "Room Type",
        [
            "Single",
            "Deluxe"
        ]
    )

    status = st.selectbox(
        "Status",
        [
            "Available",
            "Booked"
        ]
    )

    price = st.number_input(
        "Price Per Night",
        min_value=1,
        step=1
    )

    if st.button("Add Room"):

        if find_room(room_no):
            st.error("Room number already exists.")

        else:

            hotels.append(
                Hotel(
                    room_no,
                    "",          # Guest Name
                    room_type,
                    price,
                    status,
                    "",          # Phone
                    "",          # Address
                    "",          # ID proof
                    "",          # Check In
                    ""           # Check Out
                )
            )

            save_data()

            st.success("Room added successfully!")

# -----------------------------
# View Rooms
# -----------------------------

elif menu == "View Hotels":
    st.subheader("View Hotels")

    if not hotels:
        st.warning("No rooms available")

    else:
        data = []

        for hotel in hotels:
            data.append(
                {
                    "Room_no": hotel.Room_no,
                    "Room_type": hotel.Room_type,
                    "Status": hotel.Status,
                    "Price_per_night": hotel.Price_per_night

                }
            )

        df = pd.DataFrame(data)
        st.dataframe(df , use_container_width=True)

# -----------------------------
# Book Rooms
# -----------------------------
elif menu == "Book a room":

    st.subheader("Book a Room")

    Enter_room_no = st.number_input(
        "Enter Room Number",
        min_value=1,
        step=1
    )

    Enter_user_name = st.text_input(
        "Enter Customer Name"
    )

    if st.button("Book a Room"):

        hotel = find_room(Enter_room_no)

        if hotel is None:
            st.error("Room not found.")

        elif hotel.Status == "Booked":
            st.warning("Room is already booked.")

        else:
            hotel.Guest_name = Enter_user_name
            hotel.Status = "Booked"

            save_data()

            st.success("Booking Successfully!")

#-------------------------------
#check in
#-------------------------------

elif menu == "Check in guest":

    st.subheader("Check In Guest")
    room_no = st.number_input(
        "Enter room number",
        min_value=1,
        step=1
    )

    hotel = find_room(room_no)

    if hotel:
        st.write(f"Guest Name : {hotel.Guest_name}")
        

        phone = st.number_input(
            "Enter Phone Number",
            min_value=1,
            step=1
        )
        address = st.text_area("Address")

        id_proof = st.text_input("Enter ID Proof")

        check_in = st.date_input("Check-In Date")

        if st.button("Check In"):

            hotel.Phone = phone
            hotel.Address = address
            hotel.ID_Proof = id_proof
            hotel.check_in = str(check_in)

            save_data()

            st.success("Guest checked in successfully!")


    else:
        st.error("Room Not Found")

elif menu == "Check out guest":

    st.subheader("Check Out Guest")

    room_no = st.number_input(
        "Enter Room Number",
        min_value=1,
        step=1
    )

    if st.button("Check Out"):

        hotel = find_room(room_no)

        if hotel is None:
            st.error("Room not found.")

        elif hotel.Status == "Available":
            st.warning("This room is already available.")

        else:

            check_out = date.today()

            check_in = date.fromisoformat(hotel.check_in)

            days = (check_out - check_in).days

            if days == 0:
                days = 1

            total_bill = days * hotel.Price_per_night

            st.success("Check Out Successful!")

            st.write(f"Stayed : {days} Days")
            st.write(f"Price Per Night : ₹{hotel.Price_per_night}")
            st.write(f"Total Bill : ₹{total_bill}")

            hotel.Status = "Available"
            hotel.Guest_name = ""
            hotel.Phone = ""
            hotel.Address = ""
            hotel.ID_Proof = ""
            hotel.check_in = ""
            hotel.check_out = str(check_out)

            save_data()

# -----------------------------
# Generate Bill
# -----------------------------
elif menu == "Generate Bills":

    st.subheader("Generate Bill")

    room_no = st.number_input(
        "Enter Room Number",
        min_value=1,
        step=1
    )

    if st.button("Generate Bill"):

        hotel = find_room(room_no)

        if hotel is None:
            st.error("Room not found.")

        elif hotel.check_in == "":
            st.warning("Guest has not checked in.")

        else:

            check_in = date.fromisoformat(hotel.check_in)
            check_out = date.today()

            days = (check_out - check_in).days

            if days == 0:
                days = 1

            total_bill = days * hotel.Price_per_night

            st.markdown("## ========= HOTEL BILL =========")

            st.write(f"**Guest :** {hotel.Guest_name}")
            st.write(f"**Room :** {hotel.Room_no}")
            st.write(f"**Stay :** {days} Days")
            st.write(f"**Room Charge(Per Night) :** ₹{hotel.Price_per_night}")
            st.write(f"## Total Bill : ₹{total_bill}")


# -----------------------------
# Search Guest
# -----------------------------
elif menu == "Search Guest Records":

    st.subheader("Search Guest")

    guest_name = st.text_input("Enter Guest Name")

    if st.button("Search"):

        found = False

        for hotel in hotels:

            if hotel.Guest_name.lower() == guest_name.lower():

                found = True

                st.success("Guest Found")

                st.write(f"Room Number : {hotel.Room_no}")
                st.write(f"Room Type : {hotel.Room_type}")
                st.write(f"Check-In : {hotel.check_in}")

                break

        if not found:
            st.error("Guest Not Found.")

# -----------------------------
# Update Booking
# -----------------------------
elif menu == "Update Booking":

    st.subheader("Update Booking")

    old_room = st.number_input(
        "Current Room Number",
        min_value=1,
        step=1
    )

    new_room = st.number_input(
        "New Room Number",
        min_value=1,
        step=1,
        key="new_room"
    )

    if st.button("Update Booking"):

        current = find_room(old_room)
        new = find_room(new_room)

        # Room existence check
        if current is None:
            st.error("Current room not found.")

        elif new is None:
            st.error("New room not found.")

        # Same room check
        elif old_room == new_room:
            st.warning("Current room and new room cannot be the same.")

        # Check current room booking
        elif current.Status == "Available":
            st.warning("Current room is not booked.")

        # Check new room availability
        elif new.Status == "Booked":
            st.warning("New room is already booked.")

        else:

            # Copy guest details
            new.Guest_name = current.Guest_name
            new.Phone = current.Phone
            new.Address = current.Address
            new.ID_Proof = current.ID_Proof
            new.check_in = current.check_in
            new.check_out = current.check_out
            new.Status = "Booked"

            # Clear old room
            current.Guest_name = ""
            current.Phone = ""
            current.Address = ""
            current.ID_Proof = ""
            current.check_in = ""
            current.check_out = ""
            current.Status = "Available"

            save_data()

            st.success("Booking Updated Successfully!")
# -----------------------------
# Delete Booking
# -----------------------------
elif menu == "Delete Booking":

    st.subheader("Delete Booking")

    room_no = st.number_input(
        "Enter Room Number",
        min_value=1,
        step=1
    )

    if st.button("Delete Booking"):

        hotel = find_room(room_no)

        if hotel is None:
            st.error("Room not found.")

        else:

            hotel.Guest_name = ""
            hotel.Phone = ""
            hotel.Address = ""
            hotel.ID_Proof = ""
            hotel.check_in = ""
            hotel.check_out = ""
            hotel.Status = "Available"

            save_data()

            st.success("Booking Deleted Successfully.")