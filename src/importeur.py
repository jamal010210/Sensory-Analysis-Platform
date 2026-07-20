import pandas as pd


class Importer:

    def read(self, filepath):
        raise NotImplementedError


class CSVImporter(Importer):

    def read(self, filepath):
        return pd.read_csv(filepath)


class ExcelImporter(Importer):

    def read(self, filepath):
        return pd.read_excel(filepath)