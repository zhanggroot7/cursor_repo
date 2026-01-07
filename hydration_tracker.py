import datetime
import json
import os

LOG_FILE = "hydration_log.json"

def load_log():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    return []

def save_log(log_data):
    with open(LOG_FILE, "w") as f:
        json.dump(log_data, f, indent=4)

def log_water(amount_ml):
    log_data = load_log()
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "amount_ml": amount_ml,
        "note": "Water intake"
    }
    log_data.append(entry)
    save_log(log_data)
    print(f"Logged {amount_ml}ml of water.")

def show_summary():
    log_data = load_log()
    today = datetime.date.today().isoformat()
    total_today = sum(entry["amount_ml"] for entry in log_data if entry["timestamp"].startswith(today))
    print(f"Total water intake today ({today}): {total_today}ml")
    print("-" * 30)
    print("Recent entries:")
    for entry in log_data[-5:]:
        print(f"{entry['timestamp'][:16]}: {entry['amount_ml']}ml")

def main():
    while True:
        print("\n--- Hydration Tracker ---")
        print("1. Log water intake")
        print("2. Show summary")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                amount = int(input("Enter amount in ml (e.g., 250): "))
                log_water(amount)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "2":
            show_summary()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
