from manim import *
from manim_fourier_series import FourierSeries

class BasicExample(Scene):
    def construct(self):
        fs = FourierSeries(
            FourierSeries.text("G", font="arial.ttf"), # If you get the error "Cannot open resource", try changing the font to a path
            number=100,
        )

        self.add(fs.mobject)

        self.play(fs.revolve(2), run_time=20, rate_func=linear)
