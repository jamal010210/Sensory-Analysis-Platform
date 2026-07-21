from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QFileDialog,
    QListWidget,
    QListWidgetItem,
    QLabel,
    QMessageBox,
    QInputDialog
)

import pandas as pd
import settings
from analysis.registry import ANALYSIS
from data_manager import DataManager


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.data = DataManager()

        self.setWindowTitle(
            settings.APP_NAME
        )

        self.resize(
            1100,
            700
        )


        self.tabs = QTabWidget()


        self.import_button = QPushButton(
            "Import"
        )

        self.import_button.clicked.connect(
            self.import_file
        )


        layout = QVBoxLayout()

        layout.addWidget(
            self.import_button
        )

        layout.addWidget(
            self.tabs
        )

        self.setLayout(
            layout
        )


        self.create_dataset_manager()

        self.tabs.setTabsClosable(
            True
        )

        self.tabs.tabCloseRequested.connect(
            self.close_tab
        )

    # ---------------------------------
    # Dataset manager
    # ---------------------------------

    def create_dataset_manager(self):

        self.dataset_tab = QWidget()

        layout = QVBoxLayout()


        self.dataset_list = QListWidget()


        self.update_dataset_list()


        open_button = QPushButton(
            "Open"
        )


        delete_button = QPushButton(
            "Delete"
        )


        open_button.clicked.connect(
            self.open_dataset
        )


        delete_button.clicked.connect(
            self.delete_dataset
        )


        layout.addWidget(
            self.dataset_list
        )


        layout.addWidget(
            open_button
        )


        layout.addWidget(
            delete_button
        )


        self.dataset_tab.setLayout(
            layout
        )


        self.tabs.addTab(
            self.dataset_tab,
            "Datasets"
        )


    def update_dataset_list(self):

        self.dataset_list.clear()


        datasets = self.data.get_datasets()


        for dataset in datasets:

            item = QListWidgetItem(
                dataset[1]
            )

            item.setData(
                1,
                dataset[0]
            )

            self.dataset_list.addItem(
                item
            )

    # ---------------------------------
    # Open dataset
    # ---------------------------------

    def open_dataset(self):

        item = self.dataset_list.currentItem()

        if item is None:
            return

        dataset_id = item.data(1)

        dataset = self.data.get_dataset(
            dataset_id
        )

        # avoid duplicates

        for i in range(self.tabs.count()):

            if self.tabs.tabText(i) == dataset[1]:
                self.tabs.setCurrentIndex(i)
                return

        dataset_tabs = QTabWidget()

        self.create_data_tab(
            dataset_tabs,
            dataset
        )

        self.create_analysis_tab(
            dataset_tabs,
            dataset
        )

        self.tabs.addTab(
            dataset_tabs,
            dataset[1]
        )

        self.tabs.setCurrentWidget(
            dataset_tabs
        )

    # ---------------------------------
    # Create table view
    # ---------------------------------

    def create_data_tab(
            self,
            dataset_tabs,
            dataset
    ):

        tab = QWidget()

        dataset_tabs.addTab(
            tab,
            "Data"
        )

        layout = QVBoxLayout()

        table = QTableWidget()

        fields = self.data.get_columns(
            dataset[2]
        )

        rows = self.data.get_records(
            dataset[2],
            fields
        )

        table.setColumnCount(
            len(fields) + 1
        )

        table.setHorizontalHeaderLabels(
            ["ID"] + fields
        )

        table.setRowCount(
            len(rows)
        )

        for r, row in enumerate(rows):

            for c, value in enumerate(row):
                table.setItem(
                    r,
                    c,
                    QTableWidgetItem(
                        str(value)
                    )
                )

        layout.addWidget(
            table
        )

        tab.setLayout(
            layout
        )

    def create_analysis_tab(
            self,
            dataset_tabs,
            dataset
    ):

        tab = QWidget()

        tab.dataset_id = dataset[0]

        layout = QVBoxLayout()

        label = QLabel(
            "No analyses yet"
        )

        button = QPushButton(
            "New Analysis"
        )

        button.clicked.connect(
            lambda:
            self.new_analysis(
                dataset
            )
        )
        layout.addWidget(
            label
        )

        layout.addWidget(
            button
        )

        tab.setLayout(
            layout
        )

        dataset_tabs.addTab(
            tab,
            "Analysis"
        )

    # ---------------------------------
    # Run analysis
    # ---------------------------------

    def new_analysis(
            self,
            dataset
    ):

        choices = list(
            ANALYSIS.keys()
        )

        analysis_name, ok = QInputDialog.getItem(
            self,
            "Choose Analysis",
            "Analysis:",
            choices,
            0,
            False
        )

        if not ok:
            return

        analysis_class = ANALYSIS[
            analysis_name
        ]

        analysis = analysis_class()

        table_name = dataset[2]

        fields = self.data.get_columns(
            table_name
        )

        rows = self.data.get_records(
            table_name,
            fields
        )

        dataframe = pd.DataFrame(
            rows,
            columns=["id"] + fields
        )

        result = analysis.run(
            dataframe
        )

        QMessageBox.information(
            self,
            analysis.name,
            str(result)
        )

    # ---------------------------------
    # Delete dataset
    # ---------------------------------

    def delete_dataset(self):

        item = self.dataset_list.currentItem()


        if item is None:

            return


        dataset_id = item.data(1)


        dataset = self.data.get_dataset(
            dataset_id
        )


        if dataset is None:

            return



        self.data.delete_dataset(
            dataset_id
        )


        # remove open tab

        for i in range(
            self.tabs.count()
        ):

            if self.tabs.tabText(i) == dataset[1]:

                self.tabs.removeTab(i)

                break


        self.update_dataset_list()

    # ---------------------------------
    # Import
    # ---------------------------------

    def import_file(self):

        filepath, _ = QFileDialog.getOpenFileName(
            self,
            "Import Dataset",
            "",
            "Data Files (*.csv *.xlsx)"
        )


        if not filepath:

            return


        self.data.import_file(
            filepath
        )


        self.update_dataset_list()

    # ---------------------------------
    # Close
    # ---------------------------------

    def closeEvent(self,event):

        self.data.close()

        event.accept()

    # ---------------------------------
    # Close tab
    # ---------------------------------

    def close_tab(self, index):

        if self.tabs.tabText(index) == "Datasets":
            return

        self.tabs.removeTab(
            index
        )