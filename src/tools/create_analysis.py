import os
import sys


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


def write_file(path, content):

    if os.path.exists(path):
        print(f"Skipped: {os.path.basename(path)} already exists.")
        return

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Created: {path}")


def create_analysis(name):

    name_lower = name.lower().replace(" ", "_")

    class_name = (
        name.replace("_", " ")
        .title()
        .replace(" ", "")
    )

    analysis_file = os.path.join(
        BASE_DIR,
        "analysis",
        f"{name_lower}.py"
    )

    config_file = os.path.join(
        BASE_DIR,
        "gui",
        "analysis_config",
        f"{name_lower}_config.py"
    )

    view_file = os.path.join(
        BASE_DIR,
        "gui",
        "result_views",
        f"{name_lower}_view.py"
    )

    analysis_template = f'''class {class_name}Analysis:

    name = "{name}"


    def run(
            self,
            dataframe,
            parameters
    ):

        return {{

            "summary": {{}},

            "tables": {{}},

            "plots": {{}},

            "parameters": parameters

        }}
'''

    config_template = f'''from PySide6.QtWidgets import (
    QDialog
)


class {class_name}Config(QDialog):

    def __init__(
            self,
            columns
    ):

        super().__init__()

        self.columns = columns

        self.create_ui()


    def create_ui(self):

        pass


    def get_parameters(self):

        return {{}}
'''

    view_template = f'''from gui.result_views.base_result import BaseResultView


class {class_name}View(BaseResultView):

    def __init__(
            self,
            data_manager,
            analysis
    ):

        super().__init__(
            data_manager,
            analysis
        )

        self.create_ui()


    def create_ui(self):

        pass
'''

    write_file(
        analysis_file,
        analysis_template
    )

    write_file(
        config_file,
        config_template
    )

    write_file(
        view_file,
        view_template
    )

    print()
    print("Remember to update:")
    print("  - analysis/registry.py")
    print()


if __name__ == "__main__":

    if len(sys.argv) != 2:

        print(
            "Usage: python create_analysis.py <AnalysisName>"
        )

        sys.exit()

    create_analysis(
        sys.argv[1]
    )