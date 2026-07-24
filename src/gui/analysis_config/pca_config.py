from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QListWidget,
    QPushButton
)

from PySide6.QtCore import Qt


class PCAConfig(QDialog):

    def __init__(
            self,
            columns
    ):

        super().__init__()

        self.columns = columns

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()


        layout.addWidget(
            QLabel(
                "Select columns for PCA"
            )
        )


        self.column_list = QListWidget()


        self.column_list.setSelectionMode(
            QListWidget.MultiSelection
        )


        for column in self.columns:

            # Ignore ID column
            if column.lower() != "id":

                self.column_list.addItem(
                    column
                )


        layout.addWidget(
            self.column_list
        )


        button = QPushButton(
            "Run PCA"
        )


        button.clicked.connect(
            self.accept
        )


        layout.addWidget(
            button
        )


        self.setLayout(
            layout
        )


    def get_parameters(self):

        selected = []


        for item in self.column_list.selectedItems():

            selected.append(
                item.text()
            )


        return {

            "columns": selected

        }