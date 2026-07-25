import pandas as pd


class DescriptiveAnalysis:

    name = "Descriptive Statistics"


    def run(
            self,
            dataframe,
            parameters
    ):

        columns = parameters.get(
            "columns",
            dataframe.select_dtypes(
                include="number"
            ).columns.tolist()
        )


        data = dataframe[
            columns
        ]


        statistics = data.describe().T


        statistics["median"] = (
            data.median()
        )


        statistics["variance"] = (
            data.var()
        )


        missing = (
            data.isna().sum()
        )


        dtypes = (
            data.dtypes.astype(str)
        )


        return {

            "summary": {

                "rows":
                    len(data),

                "columns":
                    len(columns)

            },


            "tables": {

                "statistics":
                    statistics.to_dict(),

                "missing":
                    missing.to_dict(),

                "data_types":
                    dtypes.to_dict()

            },


            "plots": {

            },


            "parameters":
                parameters

        }