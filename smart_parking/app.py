# Smart Parking Allocation System Using Stack and Queue
# Language: Python
# Data Structures: Stack (for parked vehicles), Queue (for waiting vehicles)
# Author: [Your Name]
# IDE: PyCharm (recommended)

from collections import deque
import time

# ---------------------------
# Stack Class for Parked Cars
# ---------------------------
class ParkingLot:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.stack = []  # Stack for parked vehicles (LIFO)

    def is_full(self):
        return len(self.stack) >= self.capacity

    def is_empty(self):
        return len(self.stack) == 0

    def park_vehicle(self, vehicle_num):
        if not self.is_full():
            entry_time = time.strftime("%H:%M:%S")
            self.stack.append((vehicle_num, entry_time))
            print(f"✅ Vehicle {vehicle_num} parked successfully at {entry_time}.")
            return True
        else:
            print(f"⚠️ Parking full! Vehicle {vehicle_num} moved to waiting queue.")
            return False

    def remove_vehicle(self, vehicle_num):
        if self.is_empty():
            print("🚫 No vehicles to remove.")
            return None

        temp_stack = []
        found = False
        while self.stack:
            v_num, entry_time = self.stack.pop()
            if v_num == vehicle_num:
                exit_time = time.strftime("%H:%M:%S")
                print(f"🚗 Vehicle {v_num} exited successfully at {exit_time}.")
                found = True
                break
            else:
                temp_stack.append((v_num, entry_time))

        # Re-stack remaining cars
        while temp_stack:
            self.stack.append(temp_stack.pop())

        if not found:
            print(f"❌ Vehicle {vehicle_num} not found in parking lot.")
        return found

    def display_parked_vehicles(self):
        if self.is_empty():
            print("🅿️ Parking Lot is empty.")
        else:
            print("\nCurrent Parked Vehicles (Top -> Bottom):")
            for v_num, entry_time in reversed(self.stack):
                print(f" - {v_num} | Parked at: {entry_time}")


# -----------------------------
# Queue Class for Waiting Cars
# -----------------------------
class WaitingQueue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, vehicle_num):
        entry_time = time.strftime("%H:%M:%S")
        self.queue.append((vehicle_num, entry_time))
        print(f"🕒 Vehicle {vehicle_num} added to waiting queue at {entry_time}.")

    def dequeue(self):
        if self.queue:
            vehicle = self.queue.popleft()
            print(f"🚘 Vehicle {vehicle[0]} removed from waiting queue.")
            return vehicle
        return None

    def is_empty(self):
        return len(self.queue) == 0

    def display_waiting_queue(self):
        if self.is_empty():
            print("⛔ No vehicles waiting.")
        else:
            print("\nCurrent Waiting Queue (Front -> Rear):")
            for v_num, entry_time in self.queue:
                print(f" - {v_num} | Waiting since: {entry_time}")


# -----------------------------
# Smart Parking Allocation System
# -----------------------------
class SmartParkingSystem:
    def __init__(self, capacity=10):
        self.parking_lot = ParkingLot(capacity)
        self.waiting_queue = WaitingQueue()

    def vehicle_entry(self, vehicle_num):
        if not self.parking_lot.park_vehicle(vehicle_num):
            self.waiting_queue.enqueue(vehicle_num)

    def vehicle_exit(self, vehicle_num):
        removed = self.parking_lot.remove_vehicle(vehicle_num)
        if removed and not self.waiting_queue.is_empty():
            next_vehicle, _ = self.waiting_queue.dequeue()
            self.parking_lot.park_vehicle(next_vehicle)

    def display_status(self):
        print("\n============================")
        print("🚦 SMART PARKING STATUS")
        print("============================")
        self.parking_lot.display_parked_vehicles()
        self.waiting_queue.display_waiting_queue()
        print("============================\n")


# -----------------------------
# Main Program (Simulation Menu)
# -----------------------------
def main():
    system = SmartParkingSystem(capacity=10)

    while True:
        print("\n===== SMART PARKING ALLOCATION SYSTEM =====")
        print("1. Vehicle Entry")
        print("2. Vehicle Exit")
        print("3. Display Parking & Queue Status")
        print("4. Exit Program")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            vehicle_num = input("Enter Vehicle Number: ").upper()
            system.vehicle_entry(vehicle_num)

        elif choice == '2':
            vehicle_num = input("Enter Vehicle Number to Exit: ").upper()
            system.vehicle_exit(vehicle_num)

        elif choice == '3':
            system.display_status()

        elif choice == '4':
            print("👋 Exiting Smart Parking System. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice! Please enter a valid option (1-4).")


# Entry point
if __name__ == "__main__":
    main()
