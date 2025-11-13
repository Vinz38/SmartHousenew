import sqlite3
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QComboBox, QStackedWidget, QGroupBox, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QStatusBar, QDialog, QCheckBox, QMessageBox
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.connection = sqlite3.connect('Database_project_1.db')
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Помощник для умного дома")
        self.resize(1600, 900)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_lay = QHBoxLayout(central_widget)

        # Левый и правый блоки
        left_lay = QVBoxLayout()
        right_lay = QVBoxLayout()
        main_lay.addLayout(left_lay, 1)
        main_lay.addLayout(right_lay, 3)

        # --- QComboBox ---
        self.sections = QComboBox()
        self.sections.addItems(
            ['Главное меню', 'Умные колонки', 'Устройства для умного дома'])
        self.sections.setFixedHeight(40)
        self.sections.currentIndexChanged.connect(self.switch_section)
        left_lay.addWidget(self.sections, alignment=Qt.AlignmentFlag.AlignTop)
        left_lay.addStretch()

        # --- QStackedWidget ---
        self.stack = QStackedWidget()
        right_lay.addWidget(self.stack)

        # Добавляем три "экрана"
        self.stack.addWidget(self.create_main_menu())       # index 0
        self.stack.addWidget(self.create_speakers_page())   # index 1
        self.stack.addWidget(self.create_smart_home_page())  # index 2

    # --- Главная страница ---
    def create_main_menu(self):
        main_menu_group = QGroupBox('Главное меню')
        layout = QVBoxLayout()  # общий вертикальный layout

        # --- Текстовая часть ---
        label_me = QLabel('<b>О себе:</b>')
        label_me.setStyleSheet("font-size: 18px;")
        label_info = QLabel(
            "Я начинающий программист, обучаюсь языку программирования Python "
            "в офлайн школе <b>«Яндекс Лицей»</b> на втором году обучения.\n\n"
            "До этого учился в онлайн школе <b>«Алгоритмика»</b> 4 года."
        )
        label_info.setWordWrap(True)
        label_info.setAlignment(Qt.AlignmentFlag.AlignJustify)
        label_info.setStyleSheet("font-size: 15px;")

        label_program = QLabel('<b>Описание программы:</b>')
        label_program.setStyleSheet("font-size: 18px;")
        label_program_info = QLabel(
            "Программа «Помощник для умного дома» предназначена для управления умными колонками "
            "и устройствами для дома. Позволяет просматривать список устройств, искать нужные модели, "
            "добавлять новые устройства, а также фильтровать их по типам и брендам."
        )
        label_program_info.setWordWrap(True)
        label_program_info.setAlignment(Qt.AlignmentFlag.AlignJustify)
        label_program_info.setStyleSheet("font-size: 15px;")

        layout.addWidget(label_me)
        layout.addWidget(label_info)
        layout.addSpacing(15)
        layout.addWidget(label_program)
        layout.addWidget(label_program_info)
        layout.addSpacing(30)

        # --- Картинки с подписями ---
        images_layout = QHBoxLayout()

        # GitHub
        git_layout = QVBoxLayout()
        git_pix = QPixmap("git.png")
        git_label_pix = QLabel()
        git_label_pix.setPixmap(git_pix.scaled(
            200, 200, Qt.AspectRatioMode.KeepAspectRatio))
        git_label_pix.setAlignment(Qt.AlignmentFlag.AlignCenter)
        git_label_link = QLabel('Ссылка на мой GitHub')
        git_label_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        git_label_link.setStyleSheet("font-size: 14px;")
        git_layout.addWidget(git_label_pix)
        git_layout.addWidget(git_label_link)

        # Project
        project_layout = QVBoxLayout()
        pr_pix = QPixmap("pr.png")
        pr_label_pix = QLabel()
        pr_label_pix.setPixmap(pr_pix.scaled(
            200, 200, Qt.AspectRatioMode.KeepAspectRatio))
        pr_label_pix.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pr_label_link = QLabel('Ссылка на репозиторий проекта')
        pr_label_link.setOpenExternalLinks(True)
        pr_label_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pr_label_link.setStyleSheet("font-size: 14px;")
        project_layout.addWidget(pr_label_pix)
        project_layout.addWidget(pr_label_link)

        images_layout.addLayout(git_layout)
        images_layout.addSpacing(40)
        images_layout.addLayout(project_layout)

        layout.addLayout(images_layout)
        layout.addStretch()

        main_menu_group.setLayout(layout)
        return main_menu_group

    # --- Страница: Умные колонки ---
    def create_speakers_page(self):
        cur = self.connection.cursor()
        sql = """SELECT Name_ss, Discrioption_ss, Link_ss FROM smart_speaker"""
        res = cur.execute(sql).fetchall()

        group_smart_speaker = QGroupBox('Умные колонки')
        layout_gss = QVBoxLayout()
        self.search_ss = QLineEdit(self)
        self.search_ss.setPlaceholderText("Поиск модели умной колонки")
        button_search = QPushButton('Поиск')
        button_add_ss = QPushButton("Добавить умную колонку")
        self.statusbar = QStatusBar()
        self.table_ss = QTableWidget()
        self.table_ss.clear()
        self.table_ss.setRowCount(len(res))
        self.table_ss.setColumnCount(3)
        self.table_ss.setHorizontalHeaderLabels(
            ["Название умной колонки", "Информация о ней", "Ссылка на маркетплейс"])
        for r, row in enumerate(res):
            for c, val in enumerate(row):
                item = QTableWidgetItem(val)
                self.table_ss.setItem(r, c, item)
        header = self.table_ss.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setStretchLastSection(True)
        button_search.clicked.connect(self.button_search_funch)
        layout_gss_up = QHBoxLayout()
        layout_gss_up.addWidget(self.search_ss)
        layout_gss_up.addWidget(button_search)
        layout_gss.addLayout(layout_gss_up)
        layout_gss.addWidget(self.table_ss)
        button_add_ss.clicked.connect(self.button_add_func)
        layout_gss.addWidget(button_add_ss)
        layout_gss.addWidget(self.statusbar)
        group_smart_speaker.setLayout(layout_gss)
        return group_smart_speaker

    def button_search_funch(self):
        cur = self.connection.cursor()
        search = self.search_ss.text().strip()

        # Основной запрос: поиск по названию колонки или бренду
        sql = """
            SELECT Name_ss, Discrioption_ss, Link_ss
            FROM smart_speaker
            WHERE id_ss IN (
                SELECT id_ss FROM type_smart_speaker WHERE brend_ss LIKE ?
            )
            OR Name_ss LIKE ?
        """

        cur.execute(sql, (f'%{search}%', f'%{search}%'))
        res = cur.fetchall()

        # Если ничего не найдено — показать все записи
        if not res:
            sql_all = """SELECT Name_ss, Discrioption_ss, Link_ss FROM smart_speaker"""
            res = cur.execute(sql_all).fetchall()
            self.statusbar.showMessage(
                "Записей не найдено. Показана полная таблица.")
        else:
            self.statusbar.showMessage(f"Нашлось {len(res)} записей.")

        # Обновляем таблицу
        self.table_ss.clearContents()
        self.table_ss.setRowCount(len(res))
        self.table_ss.setColumnCount(3)
        self.table_ss.setHorizontalHeaderLabels(
            ["Название умной колонки", "Информация о ней", "Ссылка на маркетплейс"]
        )

        for r, row in enumerate(res):
            for c, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                self.table_ss.setItem(r, c, item)

        header = self.table_ss.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setStretchLastSection(True)

    def button_add_func(self):
        # Создаём диалог
        dialog = QDialog(self)
        dialog.setWindowTitle("Добавление умной колонки")
        dialog.setFixedSize(400, 250)

        layout = QVBoxLayout(dialog)

        add_name = QLineEdit()
        add_name.setPlaceholderText(
            "Введите название умной колонки (обязательно)")
        add_description = QLineEdit()
        add_description.setPlaceholderText("Введите описание (обязательно)")
        add_link = QLineEdit()
        add_link.setPlaceholderText("Введите ссылку (необязательно)")
        add_brend = QLineEdit()
        add_brend.setPlaceholderText("Введите бренд колонки (обязательно)")

        layout.addWidget(add_name)
        layout.addWidget(add_description)
        layout.addWidget(add_link)
        layout.addWidget(add_brend)

        # Кнопки "Добавить" и "Отмена"
        buttons = QHBoxLayout()
        btn_ok = QPushButton("Добавить")
        btn_cancel = QPushButton("Отмена")
        buttons.addWidget(btn_ok)
        buttons.addWidget(btn_cancel)
        layout.addLayout(buttons)

        # Закрыть без действий
        btn_cancel.clicked.connect(dialog.reject)

        def save_data():
            inf_name = add_name.text().strip()
            inf_description = add_description.text().strip()
            inf_link = add_link.text().strip() or "-"
            inf_brend = add_brend.text().strip().capitalize()

            # Проверка обязательных полей
            if not inf_name or not inf_description or not inf_brend:
                QMessageBox.warning(
                    dialog, "Ошибка", "Заполните обязательные поля!")
                return

            try:
                cur = self.connection.cursor()
                sql_search_id1 = """SELECT id_ss FROM type_smart_speaker WHERE brend_ss LIKE ? COLLATE NOCASE"""
                inf_idss = cur.execute(
                    sql_search_id1, (f"{inf_brend}%",)).fetchall()
                if len(inf_idss) == 0:
                    cur.execute(
                        "INSERT INTO type_smart_speaker(brend_ss) VALUES (?)", (inf_brend,))
                    inf_idss = cur.execute(
                        sql_search_id1, (f"%{inf_brend}%",)).fetchall()

                sql_add_ss = """INSERT INTO smart_speaker(Name_ss, Discrioption_ss, Link_ss, id_ss)
                        VALUES (?, ?, ?, ?)"""
                cur.execute(sql_add_ss, (inf_name, inf_description,
                            inf_link, inf_idss[0][0]))
                self.connection.commit()
                QMessageBox.information(
                    dialog, "Успешно", "Колонка добавлена!")
                dialog.accept()
                self.button_search_funch()  # обновить таблицу
            except Exception as e:
                QMessageBox.critical(dialog, "Ошибка базы данных", str(e))

        btn_ok.clicked.connect(save_data)

        dialog.exec()

    def create_smart_home_page(self):
        cur = self.connection.cursor()
        group_smart_home_page = QGroupBox('Устройства для умного дома')
        layout_shp = QHBoxLayout()
        left_lay_shp = QVBoxLayout()
        right_lay_shp = QVBoxLayout()
        layout_shp.addLayout(left_lay_shp)
        layout_shp.addLayout(right_lay_shp)
        group_filter = QGroupBox("Фильтры")
        layout_f = QVBoxLayout(group_filter)

        sql_search_all_gadgets = """SELECT name, description FROM sensors"""
        res = cur.execute(sql_search_all_gadgets).fetchall()

        # создание таблицы гаджетов
        self.table_shp = QTableWidget()
        self.table_shp.clear()
        self.table_shp.setRowCount(len(res))
        self.table_shp.setColumnCount(2)
        self.table_shp.setHorizontalHeaderLabels(["Название", "Описание"])
        for r, row in enumerate(res):
            for c, val in enumerate(row):
                item = QTableWidgetItem(val)
                self.table_shp.setItem(r, c, item)
        header = self.table_shp.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setStretchLastSection(True)

        # создание группы фильтров
        sql_search_namefilt = """SELECT name_device FROM type_device"""
        filters = cur.execute(sql_search_namefilt).fetchall()
        filters = [f"{i[0]}" for i in filters]
        self.checkboxes = []
        for filter in filters:
            check_box = QCheckBox(filter)
            check_box.stateChanged.connect(self.checkbox_changed)
            self.checkboxes.append(check_box)
            layout_f.addWidget(check_box)
        left_lay_shp.addWidget(self.table_shp)
        right_lay_shp.addWidget(group_filter)
        group_smart_home_page.setLayout(layout_shp)
        return group_smart_home_page

    # обработка нажатия на чекбокс
    def checkbox_changed(self, state):
        cur = self.connection.cursor()
        sender = self.sender()
        # sender.text()
        if state > 0:
            # Чекбокс выбран — фильтруем по выбранному типу
            sql_search_elem_from_filt = """
                SELECT name, description 
                FROM sensors 
                WHERE id_type_device IN (
                    SELECT id_type_device 
                    FROM type_device 
                    WHERE name_device = ? COLLATE NOCASE
                )
            """
            params = (sender.text(), )
        else:
            # Чекбокс снят — показываем все записи
            sql_search_elem_from_filt = """
                SELECT name, description 
                FROM sensors
                """
            params = ()
        res = cur.execute(sql_search_elem_from_filt, params).fetchall()
        self.table_shp.clearContents()
        self.table_shp.setRowCount(len(res))
        self.table_shp.setColumnCount(2)
        self.table_shp.setHorizontalHeaderLabels(["Название", "Описание"])
        for r, row in enumerate(res):
            for c, val in enumerate(row):
                item = QTableWidgetItem(val)
                self.table_shp.setItem(r, c, item)
        header = self.table_shp.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setStretchLastSection(True)
    # --- Обработчик переключения ---

    def switch_section(self, index):
        self.stack.setCurrentIndex(index)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MainWindow()
    ex.show()
    sys.exit(app.exec())
