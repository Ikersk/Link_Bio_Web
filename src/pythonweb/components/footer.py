import reflex as rx
import datetime
from pythonweb.styles.styles import Size
from pythonweb.styles.colors import Color, TextColor
def footer() -> rx.Component:
    return rx.hstack(
        rx.image(src="favicon.ico", 
                 box_size="50px",
                 height=Size.EXXXTRA_LARGE.value,
                 width=Size.EXXXTRA_LARGE.value,
                 ),
        rx.text(f"© {datetime.datetime.now().year} Iker Echeverria. All rights reserved.", 
        font_size=Size.MEDIUM.value, 
        color=TextColor.FOOTER.value),
        margin_bottom=Size.DEFAULT.value,
        margin_top=Size.LARGE.value,
        justify="center",
        spacing="1",
        padding_bottom=Size.SMALL.value,
    )