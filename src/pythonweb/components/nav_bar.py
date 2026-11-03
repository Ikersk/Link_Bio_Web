import reflex as rx
from pythonweb.styles import styles
from pythonweb.styles.colors import Color, TextColor
def navbar() -> rx.Component:
    return rx.hstack(
        rx.box(
            rx.text.span("Iker", color=Color.PRIMARY.value),
            rx.text.span(" Echeverria", color=Color.PRIMARY.value),
            style=styles.navbar_title_styles,
        ),
        position="sticky",
        bg=Color.CONTENT.value,
        padding_x=styles.Size.DEFAULT.value,
        padding_y=styles.Size.MEDIUM.value,
        z_index="1000",
        top=0,
    )