# AI assisted with the initial application setup and documentation.

import sys
from PyQt6.QtWidgets import QApplication
from logic import Logic

def main() -> None:
    """Initializes and launches the Bank Account Manager application."""
    app = QApplication(sys.argv)
    window = Logic()
    window.show()

    # Run the application event loop until the window is closed.
    sys.exit(app.exec())

if __name__ == "__main__":
    main()