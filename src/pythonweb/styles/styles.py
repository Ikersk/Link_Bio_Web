from enum import Enum
import reflex as rx


#constants
MAX_WIDTH = "450px"

#sizes for spacing
class Size(Enum):
    SMALL = "0.5em"
    MEDIUM = "1em"
    DEFAULT = "1.5em"
    LARGE = "2em"
    EXTRA_LARGE = "3em"
    EXXXTRA_LARGE = "4em"


#Styles

BASE_STYLES = {
    rx.button: {
        "width": "100%",
        "height": "100%",
        "padding": Size.SMALL.value,
        "border_radius": Size.MEDIUM.value,
    }
}

title_styles = dict(
    font_size=Size.LARGE.value,
    font_weight="bold",
    width="100%",
    padding_top=Size.MEDIUM.value,
)

button_title_styles = dict(
    font_size=Size.LARGE.value,
    font_weight="bold",
)


button_body_styles = dict(
    font_size=Size.MEDIUM.value,
    font_weight="normal",
)