from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)


class DataView(QWidget):

    def __init__(
            self,
            data_manager,
            dataset_id
    ):

        super().__init__()

        self.data = data_manager
        self.dataset_id = dataset_id

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()

        table = QTableWidget()

        dataframe = self.data.get_dataframe(
            self.dataset_id
        )

        table.setRowCount(
            len(dataframe)
        )

        table.setColumnCount(
            len(dataframe.columns)
        )

        table.setHorizontalHeaderLabels(
            dataframe.columns
        )

        for row in range(len(dataframe)):

            for column in range(len(dataframe.columns)):

                table.setItem(
                    row,
                    column,
                    QTableWidgetItem(
                        str(
                            dataframe.iloc[row, column]
                        )
                    )
                )

        layout.addWidget(
            table
        )

        self.setLayout(
            layout
        )