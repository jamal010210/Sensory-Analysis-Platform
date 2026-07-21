import pandas as pd


class AnalysisResult:


    def __init__(self):

        self.summary = {}

        self.tables = {}

        self.plots = {}

        self.parameters = {}


    def _convert(self, value):

        if isinstance(value, pd.DataFrame):

            return value.to_dict()


        if isinstance(value, pd.Series):

            return value.to_dict()


        if isinstance(value, dict):

            return {
                key: self._convert(item)
                for key, item in value.items()
            }


        if isinstance(value, list):

            return [
                self._convert(item)
                for item in value
            ]


        return value


    def to_dict(self):

        return {

            "summary":
                self._convert(self.summary),

            "tables":
                self._convert(self.tables),

            "plots":
                self._convert(self.plots),

            "parameters":
                self._convert(self.parameters)

        }