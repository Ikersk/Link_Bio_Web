from enum import Enum
import reflex as rx
import pythonweb.styles.colors as colors
import pythonweb.styles.fonts as fonts

#constants
MAX_WIDTH = "700px"

#sizes for spacing
class Size(Enum):
    SMALL = "0.5em"
    MEDIUM = "1em"
    DEFAULT = "1.5em"
    LARGE = "2em"
    EXTRA_LARGE = "3em"
    EXXXTRA_LARGE = "4em"


STYLESHEETS = [
    "https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap",
    "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap",
    "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap",
]

#Styles
BASE_STYLES = {
    "font_family": fonts.FontFamily.DEFAULT.value,
    "background_color": colors.Color.BACKGROUND.value,
    "box_sizing": "border-box",
    rx.button: {
        "width": "100%",
        "height": "100%",
        "padding": Size.SMALL.value,
        "border_radius": Size.MEDIUM.value,
        "background_color": colors.Color.CONTENT.value,
        "color": colors.TextColor.HEADER.value,
        "_hover": {
            "background_color": colors.Color.PRIMARY.value,
            "font_family": fonts.FontFamily.DEFAULT.value
        },
    }
}

navbar_title_styles = dict(
    font_size=Size.LARGE.value,
    font_weight=fonts.FontWeight.BOLD.value,
    font_family=fonts.FontFamily.HEADER.value,
    )

title_styles = dict(
    font_size=Size.LARGE.value,
    font_weight=fonts.FontWeight.BOLD.value,
    width="100%",
    padding_top=Size.MEDIUM.value,
    color=colors.TextColor.HEADER.value,
    font_family=fonts.FontFamily.HEADER.value,
)

button_title_styles = dict(
    font_size=[Size.MEDIUM.value, Size.DEFAULT.value, Size.LARGE.value],
    font_weight=fonts.FontWeight.BOLD.value,
    color=colors.TextColor.HEADER.value,
    font_family=fonts.FontFamily.DEFAULT.value,
    text_align="left",
    width="100%",
)

button_body_styles = dict(
    font_size=Size.MEDIUM.value,
    font_weight=fonts.FontWeight.NORMAL.value,
    color=colors.TextColor.BODY.value,
    font_family=fonts.FontFamily.DEFAULT.value,
    text_align="left",
    width="100%",
)

# BASE APP THEME

BASE_THEME = {
    rx.theme: {
        "appearance": "light",
        "has_background": True,
        "radius": "large",
        "accent_color": "teal",
    }
}