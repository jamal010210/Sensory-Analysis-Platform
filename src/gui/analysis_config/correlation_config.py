from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QListWidget,
    QPushButton,
    QComboBox
)


class CorrelationConfig(QDialog):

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
                "Select variables"
            )
        )


        self.column_list = QListWidget()

        self.column_list.setSelectionMode(
            QListWidget.MultiSelection
        )


        for column in self.columns:

            if column.lower() != "id":

                self.column_list.addItem(
                    column
                )


        layout.addWidget(
            self.column_list
        )


        layout.addWidget(
            QLabel(
                "Correlation method"
            )
        )


        self.method_box = QComboBox()

        self.method_box.addItems(
            [
                "Pearson",
                "Spearman",
                "Kendall"
            ]
        )


        layout.addWidget(
            self.method_box
        )


        button = QPushButton(
            "Run"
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

        columns = []


        for item in self.column_list.selectedItems():

            columns.append(
                item.text()
            )


        return {

            "columns": columns,

            "method":
                self.method_box.currentText()

        }