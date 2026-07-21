from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTabWidget
)


class DatasetView(QWidget):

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

        dataset = self.data.get_dataset(
            self.dataset_id
        )


        title = QLabel(
            dataset[1]
        )


        self.tabs = QTabWidget()


        # Placeholder tabs
        # They will be replaced later

        data_tab = QWidget()

        analysis_tab = QWidget()


        self.tabs.addTab(
            data_tab,
            "Data"
        )

        self.tabs.addTab(
            analysis_tab,
            "Analysis"
        )


        layout = QVBoxLayout()


        layout.addWidget(
            title
        )

        layout.addWidget(
            self.tabs
        )


        self.setLayout(
            layout
        )