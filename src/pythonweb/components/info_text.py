import reflex as rx
import pythonweb.styles.styles as styles
import pythonweb.styles.colors as colors
from pythonweb.styles.fonts import FontWeight


def info_text(title:str, body:str) -> rx.Component:
    return rx.box(
        rx.text.span(title,
                     font_weight=FontWeight.BOLD.value,
                     color=colors.Color.PRIMARY.value,),
        body, 
        font_size=styles.Size.MEDIUM.value
        )
    