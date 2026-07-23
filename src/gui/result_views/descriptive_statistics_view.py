from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from gui.result_views.base_result import BaseResultView

import json


class DescriptiveStatisticsView(BaseResultView):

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


        # Summary

        summary = self.result.get(
            "summary",
            {}
        )

        layout.addWidget(
            QLabel(
                f"Rows: {summary.get('rows')} | "
                f"Columns: {summary.get('columns')}"
            )
        )


        # Statistics table

        statistics = self.result["tables"]["statistics"]


        columns = [
            "Variable",
            "count",
            "mean",
            "std",
            "min",
            "25%",
            "50%",
            "75%",
            "max"
        ]


        table = QTableWidget()

        table.setColumnCount(
            len(columns)
        )

        table.setHorizontalHeaderLabels(
            columns
        )


        table.setRowCount(
            len(statistics)
        )


        for row, (name, values) in enumerate(
            statistics.items()
        ):

            table.setItem(
                row,
                0,
                QTableWidgetItem(name)
            )


            for col, key in enumerate(columns[1:], start=1):

                value = values.get(
                    key,
                    ""
                )

                table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        str(value)
                    )
                )


        layout.addWidget(
            table
        )


        self.setLayout(
            layout
        )