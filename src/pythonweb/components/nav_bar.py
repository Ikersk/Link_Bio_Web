import reflex as rx
from pythonweb.styles import styles
from pythonweb.styles.colors import Color, TextColor
from pythonweb.routes import Route
from pythonweb.components.ant_desing_components import antfloatbutton
import pythonweb.constants as constants

def navbar() -> rx.Component:
    return rx.hstack(
        rx.link(
        rx.box(
            rx.text.span("Iker", color=Color.PRIMARY.value),
            rx.text.span(" Echeverria", color=Color.PRIMARY.value),
            style=styles.navbar_title_styles,
        ),
        href=Route.INDEX.value,
        ),
        antfloatbutton(
            icon=rx.image(
                src=rx.asset("black_github.svg"),
                width="1.5em",
                height="1.5em",
            ),
            href=constants.GITHUB,
            ),
        position="sticky",
        bg=Color.CONTENT.value,
        width="100%",
        padding_x=[
            styles.Size.MEDIUM.value,
            styles.Size.DEFAULT.value,
            styles.Size.DEFAULT.value,
        ],
        padding_y=styles.Size.MEDIUM.value,
        z_index="1000",
        top=0,
    )