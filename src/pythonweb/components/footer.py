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
                 alt="Logo de Iker Echeverria",
                 ),
        rx.text(f"© {datetime.datetime.now().year} Iker Echeverria. All rights reserved.", 
        font_size=Size.MEDIUM.value, 
        color=TextColor.FOOTER.value,
        text_align="center",
        min_width="0",
        overflow_wrap="anywhere",
        word_break="break-word"),
        margin_bottom=Size.DEFAULT.value,
        margin_top=Size.LARGE.value,
        justify="center",
        spacing="1",
        flex_wrap="wrap",
        width="100%",
        padding_x=[
            Size.MEDIUM.value,
            Size.DEFAULT.value,
            Size.DEFAULT.value,
        ],
        padding_bottom=Size.SMALL.value,
    )