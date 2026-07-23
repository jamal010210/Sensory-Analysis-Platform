from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout
)

from gui.result_views.base_result import BaseResultView


class TextResultView(BaseResultView):

    def __init__(
            self,
            data_manager,
            analysis
    ):

        super().__init__(
            data_manager,
            analysis
        )

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()


        title = QLabel(
            self.analysis[1]
        )


        result = QLabel(
            self.analysis[4]
        )


        layout.addWidget(
            title
        )

        layout.addWidget(
            result
        )


        self.setLayout(
            layout
        )