from PySide6.QtWidgets import (
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

from gui.result_views.base_result import BaseResultView

import json


class ANOVAView(BaseResultView):

    def __init__(
            self,
            data_manager,
            analysis
    ):

        super().__init__(
            data_manager,
            analysis
        )

        self.result = json.loads(
            analysis[4]
        )

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()


        summary = self.result["summary"]


        layout.addWidget(
            QLabel(
                "One-way ANOVA"
            )
        )


        layout.addWidget(
            QLabel(
                f"Factor: {summary['factor']}"
            )
        )


        layout.addWidget(
            QLabel(
                f"Response: {summary['response']}"
            )
        )


        layout.addWidget(
            QLabel(
                "ANOVA Table"
            )
        )


        table = QTableWidget()

        table.setRowCount(
            1
        )

        table.setColumnCount(
            3
        )


        table.setHorizontalHeaderLabels(
            [
                "Source",
                "F statistic",
                "p-value"
            ]
        )


        anova = self.result["tables"]["anova"]


        table.setItem(
            0,
            0,
            QTableWidgetItem(
                summary["factor"]
            )
        )


        table.setItem(
            0,
            1,
            QTableWidgetItem(
                str(round(anova["F"], 4))
            )
        )


        table.setItem(
            0,
            2,
            QTableWidgetItem(
                str(round(anova["p"], 6))
            )
        )


        table.resizeColumnsToContents()


        layout.addWidget(
            table
        )


        # Interpretation

        if anova["p"] < 0.05:

            text = (
                "Significant difference detected "
                "(p < 0.05)"
            )

        else:

            text = (
                "No significant difference detected "
                "(p >= 0.05)"
            )


        layout.addWidget(
            QLabel(
                text
            )
        )


        self.setLayout(
            layout
        )