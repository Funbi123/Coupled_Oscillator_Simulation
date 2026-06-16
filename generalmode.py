from manim import *
import numpy as np

class CoupledOscillator(Scene):
    def construct(self):

        #Build the walls
        wall_x = -5
        wall_y = 5
        lin1 = Line(
            start = [wall_x, -2, 0],
            end = [wall_x, 2, 0],
            color = WHITE,
            stroke_width = 6
        )

        lin2 = Line(
            start = [wall_y, -2, 0],
            end = [wall_y, 2, 0],
            color =WHITE,
            stroke_width = 6
        )

        hatch1 = VGroup(*[
            Line(
                start=[wall_x, y, 0],
                end=[wall_x - 0.3, y + 0.3, 0],
                color=GRAY
            )
            for y in np.arange(-1.2, 1.5, 0.4)
        ])

        hatch2 = VGroup(*[
            Line(
                start=[wall_y, y, 0],
                end=[wall_y + 0.3, y + 0.3, 0],
                color=GRAY
            )
            for y in np.arange(-1.2, 1.5, 0.4)
        ])

        #the masses come next
        equillibrum_x = -1.5
        equillibrum_y = 1.5
        
        mass_x = Square(
            side_length= 0.8,
            stroke_color = WHITE,
            fill_color = WHITE,
            fill_opacity = 0
        ).move_to([-1.5,0,0])

        x_mass_label = MathTex("m").move_to(mass_x.get_center())

        mass_x_group = VGroup(mass_x, x_mass_label)

        mass_y = Square(
            side_length= 0.8,
            stroke_color = WHITE,
            fill_color = WHITE,
            fill_opacity = 0
        ).move_to([1.5, 0, 0])

        y_mass_label = MathTex("m").move_to(mass_y.get_center())
        mass_y_group = VGroup(mass_y, y_mass_label)


        def make_spring(start_x, end_x, y=0, n_coils= 10):
            points = []
            length = end_x - start_x

            
            x_points = np.linspace(start_x, end_x, 300)
            y_points = 0.25 * np.sin(n_coils * np.pi * np.linspace(0, 1, 300))
            points = [[x,y,0] for x, y in zip(x_points, y_points)]

            return VMobject().set_points_as_corners(points).set_color(WHITE)

        spring1 = always_redraw(lambda: make_spring(
            start_x = wall_x, 
            end_x = mass_x.get_left()[0]
                )
            )
        
        spring2 = always_redraw(lambda: make_spring(
            start_x = mass_x.get_right()[0],
            end_x = mass_y.get_left()[0]
        ))

        spring3 = always_redraw(
            lambda: make_spring(
                start_x = mass_y.get_right()[0],
                end_x = wall_y
            )
        )

        title = Tex(
            "General Motion (Superposition of Normal Modes)",
            font_size = 40
            ).to_edge(UP)
        
        freq = MathTex(
            r"\omega_1 = \sqrt{\frac{S}{m}}",
            font_size=22
        ).to_corner(UR).shift(DOWN * 1.2)

        freq2 = MathTex(
            r"\omega_2 = \sqrt{\frac{S + 2S^\prime}{m}}",
            font_size=22
        ).next_to(freq, DOWN, buff=0.4)

        self.add(lin1, lin2,hatch1, hatch2, mass_x, mass_y, x_mass_label, y_mass_label, spring1, spring2, spring3,  title, freq, freq2)

        omega1 = 1
        omega2 = np.sqrt(3)
        amp = 1

        total_time = 10
        n_cycles = 5

        def update_mass_x(mob, alpha):
            
            t = alpha * total_time * n_cycles

            x = amp * np.cos(omega1 * t) + amp * np.cos(omega2 *  t)
            mob.move_to([equillibrum_x + x, 0, 0])
            x_mass_label.move_to(mass_x.get_center())

        def update_mass_y(mob, alpha):

            t = alpha * total_time * n_cycles

            y = amp * np.cos(omega1 * t) - amp * np.cos(omega2 * t)
            mob.move_to([equillibrum_y + y, 0, 0])

            y_mass_label.move_to(mass_y.get_center())

        self.play(
            UpdateFromAlphaFunc(mass_x, update_mass_x),
            UpdateFromAlphaFunc(mass_y, update_mass_y),
            run_time = total_time,
            rate_func = linear
                  )
        self.wait(1)