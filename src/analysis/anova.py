from scipy.stats import f_oneway


class ANOVAAnalysis:

    name = "ANOVA"

    def run(
            self,
            dataframe,
            parameters
    ):

        factor = parameters["factor"]
        response = parameters["response"]

        groups = []

        for _, group in dataframe.groupby(factor):

            groups.append(
                group[response].dropna().values
            )

        f_statistic, p_value = f_oneway(
            *groups
        )

        return {

            "summary": {

                "factor": factor,

                "response": response

            },

            "tables": {

                "anova": {

                    "F": f_statistic,

                    "p": p_value

                }

            },

            "plots": {

            },

            "parameters": parameters

        }