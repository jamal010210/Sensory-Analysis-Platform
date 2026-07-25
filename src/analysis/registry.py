from .descriptive import DescriptiveAnalysis
from .correlation import CorrelationAnalysis
from .pca import PCAAnalysis
from .anova import ANOVAAnalysis


from gui.analysis_config.pca_config import PCAConfig
from gui.analysis_config.anova_config import ANOVAConfig
from gui.analysis_config.descriptive_config import DescriptiveConfig
from gui.analysis_config.correlation_config import CorrelationConfig


from gui.result_views.descriptive_view import DescriptiveStatisticsView
from gui.result_views.correlation_view import CorrelationView
from gui.result_views.pca_view import PCAView
from gui.result_views.anova_view import ANOVAView



ANALYSIS = {

    "Descriptive Statistics": {

        "analysis": DescriptiveAnalysis,

        "config": DescriptiveConfig,

        "view": DescriptiveStatisticsView

    },


    "Correlation": {

        "analysis": CorrelationAnalysis,

        "config": CorrelationConfig,

        "view": CorrelationView

    },


    "PCA": {

        "analysis": PCAAnalysis,

        "config": PCAConfig,

        "view": PCAView

    },


    "ANOVA": {

        "analysis": ANOVAAnalysis,

        "config": ANOVAConfig,

        "view": ANOVAView

    }

}