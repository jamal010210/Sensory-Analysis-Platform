import pandas as pd

from .base import Analysis


class DescriptiveAnalysis(Analysis):

    name = "Descriptive Statistics"
    analysis_type = "descriptive"


    def run(self, dataframe):

        result = dataframe.describe()

        return result