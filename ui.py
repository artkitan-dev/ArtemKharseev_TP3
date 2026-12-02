from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout,
    QGridLayout,
    QGroupBox,
    QSpinBox,
    QDoubleSpinBox,
    QLabel
)
import animator

class AnimationWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Random Animation Generator")
        self.setMinimumWidth(400)
        self.build_ui()

    def build_ui(self):
        main_layout = QVBoxLayout(self)

        #  Animation Timing
        # -------------------------------------------------
        timing_group = QGroupBox("Animation Timing")
        timing_grid = QGridLayout(timing_group)

        self.duration_spin = QSpinBox()
        self.duration_spin.setRange(1, 10000)
        self.duration_spin.setValue(100)

        self.step_spin = QSpinBox()
        self.step_spin.setRange(1, 10000)
        self.step_spin.setValue(30)

        timing_grid.addWidget(QLabel("Durations (Frames):"), 0, 0)
        timing_grid.addWidget(self.duration_spin, 0, 1)
        timing_grid.addWidget(QLabel("Step (Frames):"), 0, 2)
        timing_grid.addWidget(self.step_spin, 0, 3)

        main_layout.addWidget(timing_group)


        # même fonction, valeurs différentes
        # -------------------------------------------------
        translate_group, self.translate_spins = self.build_parameter_group(
            "Translate Parameters", -1000, 1000, -5, 5)
        rotate_group, self.rotate_spins = self.build_parameter_group(
            "Rotate Parameters", -360, 360, -180, 180)
        scale_group, self.scale_spins = self.build_parameter_group(
            "Scale Parameters", 0.01, 1000, 1, 2)

        main_layout.addWidget(translate_group)
        main_layout.addWidget(rotate_group)
        main_layout.addWidget(scale_group)

        # BOUTON GENERATE
        # -------------------------------------------------
        self.generate_button = QPushButton("Generate")
        self.generate_button.clicked.connect(self.on_generate_clicked)
        main_layout.addWidget(self.generate_button)

    def build_parameter_group(self, title, range_min, range_max,
                              default_min, default_max):
        group = QGroupBox(title)
        grid = QGridLayout(group)
        spins = {}# dictionnaire 

        # (nom de la ligne, valeur par défaut de cette ligne)
        rows = [("min", default_min), ("max", default_max)]

        for row, (limit, default_value) in enumerate(rows):
            # pour chaque line, on crée 3 colonnes x, y, z
            for column, axis in enumerate("xyz"):

                # création d'un spin box
                spin = QDoubleSpinBox()
                spin.setRange(range_min, range_max)
                spin.setValue(default_value)

                # on range ca dans le dictionnaire
                name = limit + "_" + axis
                spins[name] = spin

                # label dans le widget
                label_text = limit + " " + axis + ":"

                # chaque axe prend 2 colonnes - un multiplicateur de 2 (0,2,4...)
                grid.addWidget(QLabel(label_text), row, column * 2)
                grid.addWidget(spin, row, column * 2 + 1)

        return group, spins

    #transform les chiffres des spins en valeurs
    def read_values(self, spins):
        values = {}# dictionnaire 

        #parcours chaque nom et spinbox du dictionnaire
        for name, spin in spins.items():
            values[name] = spin.value()# range ca dans values sous le même nom, ex: values[min_x] = -5
        return values

    def on_generate_clicked(self):
        animator.generate_random_animation(
            self.duration_spin.value(),
            self.step_spin.value(),
            self.read_values(self.translate_spins),
            self.read_values(self.rotate_spins),
            self.read_values(self.scale_spins)
        )
# correction