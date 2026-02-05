from src.business_logic.fine_manager import FineManager


class CLI:
    def __init__(self):
        self.fine_manager = FineManager()

    def display_menu(self):
        print("\n=== Traffic Violation Fine Accounting System ===")
        print("1. Create New Fine")
        print("2. View Fine by ID")
        print("3. View Fines by License Plate")
        print("4. Exit")
        return input("Enter your choice (1-4): ")

    def run(self):
        while True:
            choice = self.display_menu()
            try:
                if choice == "1":
                    self._create_fine_flow()
                elif choice == "2":
                    self._view_fine_by_id_flow()
                elif choice == "3":
                    self._view_fines_by_plate_flow()
                elif choice == "4":
                    print("Exiting system...")
                    break
                else:
                    print("Invalid choice. Please enter 1-4.")
            except ValueError as e:
                print(f"Error: {e}")

    def _create_fine_flow(self):
        print("\n--- Create New Fine ---")
        license_plate = input("Enter license plate: ")
        print(f"Valid violation types: {', '.join(self.fine_manager.valid_violation_types)}")
        violation_type = input("Enter violation type: ")
        violation_date = input("Enter violation date (YYYY-MM-DD): ")
        amount = input("Enter fine amount: ")

        fine = self.fine_manager.create_fine(license_plate, violation_type, violation_date, amount)
        print(f"Fine created successfully! Fine ID: {fine['id']}")

    def _view_fine_by_id_flow(self):
        fine_id = int(input("\nEnter fine ID: "))
        fine = self.fine_manager.get_fine_details(fine_id)
        self._print_fine(fine)

    def _view_fines_by_plate_flow(self):
        plate = input("\nEnter license plate: ")
        fines = self.fine_manager.get_fines_by_plate(plate)
        if not fines:
            print("No fines found for this license plate.")
            return
        for fine in fines:
            self._print_fine(fine)
            print("-" * 30)

    @staticmethod
    def _print_fine(fine):
        print(f"\nFine ID: {fine['id']}")
        print(f"License Plate: {fine['license_plate']}")
        print(f"Violation Type: {fine['violation_type']}")
        print(f"Date: {fine['violation_date']}")
        print(f"Amount: ${fine['amount']:.2f}")
        print(f"Status: {fine['status']}")