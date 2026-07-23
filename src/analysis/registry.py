from .descriptive import DescriptiveAnalysis
from .correlation import CorrelationAnalysis
from .pca import PCAAnalysis


ANALYSIS = {

    "Descriptive Statistics":
        DescriptiveAnalysis,

    "Correlation":
        CorrelationAnalysis,

    "PCA":
        PCAAnalysis

}