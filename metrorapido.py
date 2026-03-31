from tkinter import *
from tkinter import messagebox
import tkinter as tk

# Sample metro stations (Hyderabad Metro)
metro_stations = [
    "Miyapur", "JNTU College", "KPHB Colony", "Kukatpally", "Balanagar",
    "Moosapet", "Bharat Nagar", "Erragadda", "ESI Hospital", "SR Nagar",
    "Ameerpet", "Punjagutta", "Irrum Manzil", "Khairatabad", "Lakdi-ka-pul",
    "Assembly", "Nampally", "Gandhi Bhavan", "Osmania Medical College",
    "MG Bus Station", "Malakpet", "New Market", "Musarambagh", "Dilsukhnagar",
    "Chaitanyapuri", "Victoria Memorial", "LB Nagar"
]

# Sample fare calculation (simplified)
def calculate_metro_fare(source, dest):
    # Simple distance-based fare
    source_index = metro_stations.index(source)
    dest_index = metro_stations.index(dest)
    distance = abs(dest_index - source_index)
    fare = 10 + distance * 5  # Base 10 + 5 per station
    return fare

# Cab fare calculation (simplified)
def calculate_cab_fare(distance_km, cab_type):
    rates = {"Economy": 10, "Standard": 15, "Premium": 20}
    return distance_km * rates[cab_type]

class MetroCabApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MetroRapido - Integrated Metro & Cab Booking")
        self.root.config(bg="cyan")

        # Metro Booking Section
        tk.Label(root, text="Metro Ticket Booking", font=("Arial", 16, "bold"), bg="cyan").pack(pady=10)

        tk.Label(root, text="From Station:", bg="cyan").pack()
        self.source_var = StringVar()
        self.source_menu = OptionMenu(root, self.source_var, *metro_stations)
        self.source_menu.pack()

        tk.Label(root, text="To Station:", bg="cyan").pack()
        self.dest_var = StringVar()
        self.dest_menu = OptionMenu(root, self.dest_var, *metro_stations)
        self.dest_menu.pack()

        tk.Label(root, text="Number of Passengers:", bg="cyan").pack()
        self.passengers_entry = Entry(root)
        self.passengers_entry.pack()

        self.book_metro_btn = Button(root, text="Book Metro Ticket", command=self.book_metro)
        self.book_metro_btn.pack(pady=10)

        # Cab Continuation Section (initially hidden)
        self.cab_frame = Frame(root, bg="cyan")
        tk.Label(self.cab_frame, text="Continue Journey by Cab", font=("Arial", 14, "bold"), bg="cyan").pack(pady=10)

        self.cab_label = tk.Label(self.cab_frame, text="", bg="cyan")
        self.cab_label.pack()

        tk.Label(self.cab_frame, text="Final Destination (Address):", bg="cyan").pack()
        self.final_dest_entry = Entry(self.cab_frame)
        self.final_dest_entry.pack()

        tk.Label(self.cab_frame, text="Cab Type:", bg="cyan").pack()
        self.cab_type_var = StringVar(value="Economy")
        self.cab_menu = OptionMenu(self.cab_frame, self.cab_type_var, "Economy", "Standard", "Premium")
        self.cab_menu.pack()

        tk.Label(self.cab_frame, text="Distance from Metro End to Final Dest (km):", bg="cyan").pack()
        self.cab_distance_entry = Entry(self.cab_frame)
        self.cab_distance_entry.pack()

        self.book_cab_btn = Button(self.cab_frame, text="Book Cab", command=self.book_cab)
        self.book_cab_btn.pack(pady=10)

        self.total_label = tk.Label(self.cab_frame, text="", bg="cyan")
        self.total_label.pack()

        self.confirm_btn = Button(self.cab_frame, text="Confirm Complete Booking", command=self.confirm_booking, state=DISABLED)
        self.confirm_btn.pack(pady=10)

        # Variables to store booking info
        self.metro_fare = 0
        self.cab_fare = 0
        self.total_fare = 0

    def book_metro(self):
        source = self.source_var.get()
        dest = self.dest_var.get()
        passengers = self.passengers_entry.get()

        if not source or not dest or not passengers:
            messagebox.showerror("Error", "Please fill all fields for metro booking.")
            return

        try:
            passengers = int(passengers)
        except ValueError:
            messagebox.showerror("Error", "Number of passengers must be a number.")
            return

        if source == dest:
            messagebox.showerror("Error", "Source and destination cannot be the same.")
            return

        self.metro_fare = calculate_metro_fare(source, dest) * passengers
        messagebox.showinfo("Metro Booking", f"Metro ticket booked from {source} to {dest} for {passengers} passenger(s).\nFare: ₹{self.metro_fare}")

        # Show cab option
        self.cab_label.config(text=f"Your metro journey ends at {dest}. Continue to your final destination by cab?")
        self.cab_frame.pack(pady=20)

    def book_cab(self):
        final_dest = self.final_dest_entry.get()
        cab_type = self.cab_type_var.get()
        distance = self.cab_distance_entry.get()

        if not final_dest or not distance:
            messagebox.showerror("Error", "Please fill all fields for cab booking.")
            return

        try:
            distance = float(distance)
        except ValueError:
            messagebox.showerror("Error", "Distance must be a number.")
            return

        self.cab_fare = calculate_cab_fare(distance, cab_type)
        self.total_fare = self.metro_fare + self.cab_fare

        self.total_label.config(text=f"Cab Fare: ₹{self.cab_fare}\nTotal Fare (Metro + Cab): ₹{self.total_fare}")
        self.confirm_btn.config(state=NORMAL)

    def confirm_booking(self):
        messagebox.showinfo("Booking Confirmed", f"Your complete journey booking is confirmed.\nTotal Fare: ₹{self.total_fare}")
        # Reset or close
        self.cab_frame.pack_forget()
        self.source_var.set("")
        self.dest_var.set("")
        self.passengers_entry.delete(0, END)
        self.final_dest_entry.delete(0, END)
        self.cab_distance_entry.delete(0, END)
        self.total_label.config(text="")
        self.confirm_btn.config(state=DISABLED)
        self.metro_fare = 0
        self.cab_fare = 0
        self.total_fare = 0

# Run the app
if __name__ == "__main__":
    root = Tk()
    app = MetroCabApp(root)
    root.mainloop()
