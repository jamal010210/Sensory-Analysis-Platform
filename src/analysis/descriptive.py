from analysis.base import Analysis
from analysis.result import AnalysisResult


class DescriptiveAnalysis:

    name = "Descriptive Statistics"


    def run(
            self,
            dataframe,
            parameters
    ):

        result = AnalysisResult()


        result.summary = {

            "rows": len(dataframe),

            "columns": len(dataframe.columns)

        }


        result.tables = {

            "statistics":
                dataframe.describe()

        }


        result.parameters = {

            "method":
                "describe"

        }


        return result.to_dict()