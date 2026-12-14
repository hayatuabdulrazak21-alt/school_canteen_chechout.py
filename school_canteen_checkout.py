import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QGridLayout, QLabel, QLineEdit,
    QMessageBox, QPushButton, QTextEdit, QWidget,
)
# Dictionary of products and their prices (naira)
PRODUCTS = {
    "Meat Pie": 1000,
    "Sausage Roll": 500,
    "Bottled Water": 250,
    "Soft Drink": 500,
    "Jollof Rice": 1500,
    "Chicken & Chips": 2000,
    "Fruit Juice": 1000,
}


def naira(amount):
    """Format a number as naira, e.g. ₦1,250.00"""
    return f"₦{amount:,.2f}"


class CanteenApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("School Canteen Checkout")
        self.resize(520, 640)

        # List of order items; each item is a dict: name, price, qty
        self.order = []
        self.order_closed = False  # True after a successful checkout

        self.build_ui()
        self.refresh_summary()
