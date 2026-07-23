from PySide6.QtWidgets import QWidget


class BaseResultView(QWidget):

    def __init__(
            self,
            data_manager,
            analysis
    ):

        super().__init__()

        self.data = data_manager
        self.analysis = analysis