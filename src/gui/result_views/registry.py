from gui.result_views.text_result import TextResultView
from gui.result_views.descriptive_statistics_view import DescriptiveStatisticsView
from gui.result_views.correlation_view import CorrelationView


RESULT_VIEWS = {

    "Descriptive Statistics": DescriptiveStatisticsView,

    "Correlation": CorrelationView,

    "PCA": TextResultView,

    "ANOVA": TextResultView

}