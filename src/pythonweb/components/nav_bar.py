import reflex as rx
from pythonweb.styles import styles

def navbar() -> rx.Component:
    return rx.hstack(
        rx.text("Hola Mundo", size="6", font_weight="bold"),
        position="sticky",
        bg="indigo",
        padding_x=styles.Size.SMALL.value,
        padding_y=styles.Size.SMALL.value,
        z_index="999",
        top=0,
    )