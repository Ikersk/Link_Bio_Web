import reflex as rx
import pythonweb.styles.styles as styles
from pythonweb.components.link_icon import link_icon
from pythonweb.components.info_text import info_text
from pythonweb.styles.colors import TextColor
import pythonweb.styles.colors as style
from pythonweb.styles.fonts import FontFamily, FontWeight


def header() -> rx.Component:
        return rx.vstack(
                rx.hstack(
                        rx.avatar(fallback="IE",
                                size="8",
                                variant="solid",
                                color_scheme="teal",
                                radius="small",
                                src="foto.jpeg",
                                alt="Foto de Iker Echeverria",
                                padding="1px",
                                border="2px solid",
                                border_color=style.Color.PRIMARY.value,
                                flex_shrink="0",
                                ),
                        rx.vstack(
                                rx.text("Iker Echeverria", 
                                        font_size=[
                                                styles.Size.LARGE.value,
                                                styles.Size.EXTRA_LARGE.value,
                                                styles.Size.EXTRA_LARGE.value,
                                        ], 
                                        font_weight=FontWeight.BOLD.value,
                                        font_family=FontFamily.HEADER.value,
                                        width="100%",
                                        overflow_wrap="anywhere",
                                        word_break="break-word"),
                                rx.text("Software Engineer",
                                        font_size=styles.Size.MEDIUM.value, 
                                        font_weight=FontWeight.NORMAL.value,
                                        font_family=FontFamily.HEADER.value,
                                        width="100%",
                                        overflow_wrap="anywhere",
                                        word_break="break-word"),
                                rx.hstack(
                                link_icon("https://www.linkedin.com/in/iker-echeverria/", style.Color.PRIMARY.value, "linkedin.svg", "LinkedIn"),
                                link_icon("https://github.com/iker-echeverria", style.Color.PRIMARY.value, "github.svg", "GitHub"),
                                link_icon("https://www.instagram.com/iker.echeverria/", style.Color.PRIMARY.value, "instagram.svg", "Instagram"),
                                link_icon("https://twitter.com/Ikersk", style.Color.PRIMARY.value, "twtter.svg", "Twitter"),
                                spacing="3",
                                ),
                        spacing="1",
                        width="100%",
                        min_width="0",
                        ),
                        spacing="5",
                        width="100%",
                ),
                rx.flex(info_text("+2 ", "Años de experiencia"),
                        rx.spacer(),
                        info_text("+2 ", "Años de experiencia"),
                        rx.spacer(),
                        info_text("+2 ", "Años de experiencia"),
                        width="100%",
                        padding_y=styles.Size.SMALL.value,
                        gap=styles.Size.DEFAULT.value,
                        flex_wrap="wrap",
                
                ),
                
                rx.text("""Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                        consectetur adipiscing elitSoftware Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                        consectetur adipiscing elit. Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                        consectetur adipiscing elit. Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                        consectetur adipiscing elit""",
                        size="2", 
                        color=TextColor.BODY.value,
                        text_align="justify",
                        ),
                        spacing="5",
                        width="100%",
                        padding_y=styles.Size.SMALL.value,
                )