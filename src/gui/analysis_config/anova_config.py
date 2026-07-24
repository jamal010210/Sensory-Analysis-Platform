from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QPushButton
)


class ANOVAConfig(QDialog):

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
            QLabel("Factor")
        )

        self.factor_box = QComboBox()

        self.factor_box.addItems(
            self.columns
        )

        layout.addWidget(
            self.factor_box
        )

        layout.addWidget(
            QLabel("Response")
        )

        self.response_box = QComboBox()

        self.response_box.addItems(
            self.columns
        )

        layout.addWidget(
            self.response_box
        )

        ok_button = QPushButton(
            "OK"
        )

        ok_button.clicked.connect(
            self.accept
        )

        layout.addWidget(
            ok_button
        )

        self.setLayout(
            layout
        )


    def get_parameters(self):

        return {

            "factor":
                self.factor_box.currentText(),

            "response":
                self.response_box.currentText()

        }