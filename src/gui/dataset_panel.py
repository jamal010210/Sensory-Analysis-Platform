from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QFileDialog,
    QMessageBox
)

from PySide6.QtCore import Signal



class DatasetPanel(QWidget):

    dataset_selected = Signal(int)


    def __init__(self, data_manager):

        super().__init__()

        self.data = data_manager


        self.dataset_list = QListWidget()


        self.import_button = QPushButton(
            "Import"
        )

        self.delete_button = QPushButton(
            "Delete"
        )


        self.import_button.clicked.connect(
            self.import_dataset
        )

        self.delete_button.clicked.connect(
            self.delete_dataset
        )

        self.dataset_list.itemDoubleClicked.connect(
            self.select_dataset
        )


        layout = QVBoxLayout()


        layout.addWidget(
            self.dataset_list
        )

        layout.addWidget(
            self.import_button
        )

        layout.addWidget(
            self.delete_button
        )


        self.setLayout(
            layout
        )


        self.load_datasets()



    def load_datasets(self):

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



    def import_dataset(self):

        filepath, _ = QFileDialog.getOpenFileName(
            self,
            "Import Dataset",
            "",
            "Data (*.csv *.xlsx)"
        )


        if not filepath:

            return


        self.data.import_file(
            filepath
        )


        self.load_datasets()



    def delete_dataset(self):

        item = self.dataset_list.currentItem()


        if item is None:

            return


        dataset_id = item.data(1)


        confirm = QMessageBox.question(
            self,
            "Delete",
            "Delete dataset?"
        )


        if confirm != QMessageBox.Yes:

            return


        self.data.delete_dataset(
            dataset_id
        )


        self.load_datasets()



    def select_dataset(self):

        item = self.dataset_list.currentItem()


        if item is None:

            return


        dataset_id = item.data(1)


        self.dataset_selected.emit(
            dataset_id
        )