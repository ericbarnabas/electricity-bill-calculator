import json
from datetime import datetime


class Customer:
    def __init__(self, name, meter_number, band):
        self.name = name
        self.meter_number = meter_number
        self.band = band

    def to_dict(self):
        return {
            "name": self.name,
            "meter_number": self.meter_number,
            "band": self.band,
        }


class BillCalculator:
    TARIFF_RATES = {
        "A": 225.00,
        "B": 68.49,
        "C": 62.33,
        "D": 56.18,
        "E": 50.12,
    }

    def __init__(self, filename="bills.json"):
        self.filename = filename
        self.records = self.load()

    def load(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def save(self):
        with open(self.filename, "w") as f:
            json.dump(self.records, f, indent=2)

    def calculate_bill(self, customer, units_used):
        rate = self.TARIFF_RATES.get(customer.band.upper(), 0)
        energy_charge = units_used * rate
        fixed_charge = 750.00
        vat = energy_charge * 0.075
        total = energy_charge + fixed_charge + vat

        bill = {
            "name": customer.name,
            "meter_number": customer.meter_number,
            "band": customer.band.upper(),
            "units_used": units_used,
            "rate_per_kwh": rate,
            "energy_charge": round(energy_charge, 2),
            "fixed_charge": fixed_charge,
            "vat": round(vat, 2),
            "total": round(total, 2),
            "date": datetime.now().strftime("%Y-%m-%d"),
        }
        self.records.append(bill)
        self.save()
        return bill

    def display_bill(self, bill):
        print("\n" + "=" * 45)
        print("       ELECTRICITY BILL RECEIPT")
        print("=" * 45)
        print(f"Customer Name   : {bill['name']}")
        print(f"Meter Number    : {bill['meter_number']}")
        print(f"Tariff Band     : Band {bill['band']}")
        print(f"Date            : {bill['date']}")
        print("-" * 45)
        print(f"Units Used      : {bill['units_used']} kWh")
        print(f"Rate per kWh    : N{bill['rate_per_kwh']:.2f}")
        print(f"Energy Charge   : N{bill['energy_charge']:.2f}")
        print(f"Fixed Charge    : N{bill['fixed_charge']:.2f}")
        print(f"VAT (7.5%)      : N{bill['vat']:.2f}")
        print("-" * 45)
        print(f"TOTAL DUE       : N{bill['total']:.2f}")
        print("=" * 45)

    def view_all_records(self):
        if not self.records:
            print("No billing records found.")
            return
        print(f"\n{'Name':<20} {'Meter':<12} {'Band':<6} {'Units':<8} {'Total (N)'}")
        print("-" * 60)
        for r in self.records:
            print(
                f"{r['name']:<20} {r['meter_number']:<12} "
                f"{r['band']:<6} {r['units_used']:<8} {r['total']:.2f}"
            )

    def run(self):
        while True:
            print("\n--- Electricity Bill Calculator ---")
            print("1. Calculate new bill")
            print("2. View all records")
            print("3. View tariff bands")
            print("4. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                name = input("Customer name: ")
                meter = input("Meter number: ")
                print("Bands: A (Commercial) B C D E (Residential)")
                band = input("Tariff band (A-E): ")
                if band.upper() not in self.TARIFF_RATES:
                    print("Invalid band. Please enter A, B, C, D, or E.")
                    continue
                try:
                    units = float(input("Units consumed (kWh): "))
                except ValueError:
                    print("Invalid units. Please enter a number.")
                    continue
                customer = Customer(name, meter, band)
                bill = self.calculate_bill(customer, units)
                self.display_bill(bill)

            elif choice == "2":
                self.view_all_records()

            elif choice == "3":
                print("\n--- NERC Tariff Bands ---")
                for band, rate in self.TARIFF_RATES.items():
                    print(f"  Band {band}: N{rate:.2f} per kWh")

            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Try again.")


if __name__ == "__main__":
    calculator = BillCalculator()
    calculator.run()