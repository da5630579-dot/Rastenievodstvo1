import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QVBoxLayout, QPushButton, QComboBox, 
                             QHBoxLayout, QTableWidget, QTableWidgetItem, QGridLayout)
from PyQt5.QtCore import Qt

class MyProject(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Баланс продукции растениеводства")
        self.setGeometry(0, 0, 800, 800)
        
        main_layout = QVBoxLayout(self)
        
        title_label = QLabel("Вариант 9: Баланс продукции растениеводства")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        main_layout.addWidget(title_label)
        
        grid_layout = QGridLayout()
        
        row = 0
        grid_layout.addWidget(QLabel("Тип культуры:"), row, 0)
        self.culture_combo = QComboBox()
        self.culture_combo.addItems(["подсолнечник", "ячмень", "пшеница"])
        self.culture_combo.currentTextChanged.connect(self.update_yield)
        grid_layout.addWidget(self.culture_combo, row, 1)
        
        row += 1
        grid_layout.addWidget(QLabel("Урожайность, ц/га:"), row, 0)
        self.yield_label = QLabel("35")
        grid_layout.addWidget(self.yield_label, row, 1)
        
        self.yields = {
            "подсолнечник": 35,
            "ячмень": 30,
            "пшеница": 31
        }
        
        row += 1
        grid_layout.addWidget(QLabel("Площадь посева, га:"), row, 0)
        self.area_edit = QLineEdit()
        self.area_edit.setPlaceholderText("Введите площадь")
        grid_layout.addWidget(self.area_edit, row, 1)
        
        row += 1
        self.production_btn = QPushButton("Объем производства, ц")
        self.production_btn.clicked.connect(self.calculate_production)
        grid_layout.addWidget(self.production_btn, row, 0)
        
        self.production_result = QLineEdit()
        self.production_result.setReadOnly(True)
        grid_layout.addWidget(self.production_result, row, 1)
        
        row += 1
        separator = QLabel("___________________________")
        grid_layout.addWidget(separator, row, 0, 1, 2)
        
        row += 1
        grid_layout.addWidget(QLabel("Объем приобретения, ц:"), row, 0)
        self.purchase_edit = QLineEdit()
        self.purchase_edit.setPlaceholderText("Введите объем приобретения")
        grid_layout.addWidget(self.purchase_edit, row, 1)
        
        row += 1
        grid_layout.addWidget(QLabel("Реализация работникам, ц:"), row, 0)
        self.sale_workers_edit = QLineEdit()
        self.sale_workers_edit.setPlaceholderText("Введите объем реализации")
        grid_layout.addWidget(self.sale_workers_edit, row, 1)
        
        row += 1
        grid_layout.addWidget(QLabel("Реализация сторонним организациям, ц:"), row, 0)
        self.sale_orgs_edit = QLineEdit()
        self.sale_orgs_edit.setPlaceholderText("Введите объем реализации")
        grid_layout.addWidget(self.sale_orgs_edit, row, 1)
        
        row += 1
        self.sales_btn = QPushButton("Общий объем реализации, ц")
        self.sales_btn.clicked.connect(self.calculate_sales)
        grid_layout.addWidget(self.sales_btn, row, 0)
        
        self.sales_result = QLineEdit()
        self.sales_result.setReadOnly(True)
        grid_layout.addWidget(self.sales_result, row, 1)
        
        row += 1
        grid_layout.addWidget(QLabel("На семена, ц:"), row, 0)
        self.seeds_edit = QLineEdit()
        self.seeds_edit.setPlaceholderText("Введите объем на семена")
        grid_layout.addWidget(self.seeds_edit, row, 1)
        
        main_layout.addLayout(grid_layout)
        
        self.balance_btn = QPushButton("Баланс продукции")
        self.balance_btn.clicked.connect(self.calculate_balance)
        main_layout.addWidget(self.balance_btn)
        
        self.balance_table = QTableWidget()
        self.balance_table.setRowCount(5)
        self.balance_table.setColumnCount(2)
        self.balance_table.setHorizontalHeaderLabels(["Направления", "Значение, ц"])
        
        row_labels = [
            "Остаток на начало периода",
            "Произведено",
            "Приобретено",
            "Реализация",
            "На семена",
            "Остаток на конец периода"
        ]
        self.balance_table.setRowCount(len(row_labels))
        
        for i, label in enumerate(row_labels):
            item = QTableWidgetItem(label)
            self.balance_table.setItem(i, 0, item)
        
        main_layout.addWidget(self.balance_table)
        
    def update_yield(self):
        culture = self.culture_combo.currentText()
        self.yield_label.setText(str(self.yields[culture]))
        
    def calculate_production(self):
        try:
            area = float(self.area_edit.text())
            yield_value = float(self.yield_label.text())
            production = area * yield_value
            self.production_result.setText(f"{production:.2f}")
        except ValueError:
            self.production_result.setText("Ошибка ввода")
            
    def calculate_sales(self):
        try:
            sales_workers = float(self.sale_workers_edit.text()) if self.sale_workers_edit.text() else 0
            sales_orgs = float(self.sale_orgs_edit.text()) if self.sale_orgs_edit.text() else 0
            total_sales = sales_workers + sales_orgs
            self.sales_result.setText(f"{total_sales:.2f}")
        except ValueError:
            self.sales_result.setText("Ошибка ввода")
            
    def calculate_balance(self):
        try:
            production = float(self.production_result.text()) if self.production_result.text() else 0
            purchase = float(self.purchase_edit.text()) if self.purchase_edit.text() else 0
            sales_workers = float(self.sale_workers_edit.text()) if self.sale_workers_edit.text() else 0
            sales_orgs = float(self.sale_orgs_edit.text()) if self.sale_orgs_edit.text() else 0
            seeds = float(self.seeds_edit.text()) if self.seeds_edit.text() else 0
            
            total_sales = sales_workers + sales_orgs
            start_balance = 2000
            end_balance = start_balance + production + purchase - total_sales - seeds
            
            values = [
                start_balance,
                production,
                purchase,
                total_sales,
                seeds,
                end_balance
            ]
            
            for i, value in enumerate(values):
                item = QTableWidgetItem(f"{value:.2f}")
                item.setTextAlignment(Qt.AlignCenter)
                self.balance_table.setItem(i, 1, item)
                
        except ValueError:
            for i in range(self.balance_table.rowCount()):
                item = QTableWidgetItem("Ошибка")
                self.balance_table.setItem(i, 1, item)

app = QApplication(sys.argv)
wind = MyProject()
wind.show()
sys.exit(app.exec_())