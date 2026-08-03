import sys
import psycopg2

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QListWidget,
    QLabel,
    QLineEdit
)


conn = psycopg2.connect(
    dbname="shop_db",
    user="GeeksAdmin",
    password="1234",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Каталог товаров")

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Название товара"))
        self.name_edit = QLineEdit()

        layout.addWidget(self.name_edit)

        layout.addWidget(QLabel("Цена"))
        self.price_edit = QLineEdit()

        layout.addWidget(self.price_edit)

        btn_add = QPushButton("Добавить")
        btn_add.clicked.connect(self.add_product)

        layout.addWidget(btn_add)

        btn_show = QPushButton("Показать")
        btn_show.clicked.connect(self.show_product)

        layout.addWidget(btn_show)

        self.list = QListWidget()

        layout.addWidget(self.list)

    def add_product(self):
        name = self.name_edit.text()
        price = self.price_edit.text()

        cursor.execute(
            "INSERT INTO products (name, price) VALUES (%s, %s)",
            (name, price)
        )

        conn.commit()

        self.name_edit.clear()
        self.price_edit.clear()

    def show_product(self):
        self.list.clear()

        cursor.execute("SELECT * FROM products ORDER BY id")

        for product_id, name, price in cursor.fetchall():
            self.list.addItem(
                f"{product_id}. {name} -- {price}",
            )


app = QApplication(sys.argv)
window = Window()
window.show()
app.exec()
cursor.close()
conn.close()
