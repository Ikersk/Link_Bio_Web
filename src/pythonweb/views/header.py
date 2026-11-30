import reflex as rx
import pythonweb.styles.styles as styles
from pythonweb.components.link_icon import link_icon
from pythonweb.components.info_text import info_text
from pythonweb.styles.colors import TextColor
import pythonweb.styles.colors as style
from pythonweb.styles.fonts import FontFamily, FontWeight
from pythonweb import constants as const


def header(details: bool=True) -> rx.Component:
        return rx.vstack(
                rx.hstack(
                        rx.avatar(fallback="IE",
                                size="9",
                                variant="solid",
                                color_scheme="teal",
                                radius="small",
                                src="foto.jpeg",
                                padding="0px",
                                border="2px solid",
                                border_color=style.Color.PRIMARY.value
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
                                link_icon(const.LINKEDIN, style.Color.PRIMARY.value, "linkedin.svg"),
                                link_icon(const.GITHUB, style.Color.PRIMARY.value, "github.svg"),
                                link_icon(const.INSTAGRAM, style.Color.PRIMARY.value, "instagram.svg"),
                                link_icon(const.XTWITTER, style.Color.PRIMARY.value, "twtter.svg"),
                                spacing="3",
                                ),
                        spacing="0",
                        width="100%",
                        min_width="0",
                        ),
                        spacing="5",            
                        width="100%",
                ),
                rx.cond(
                        details,
                        rx.box(
                        rx.flex(
                                info_text("+2 ", "Años de experiencia"),
                                rx.spacer(),
                                info_text("+2 ", "Años de experiencia"),
                                rx.spacer(),
                                info_text("+2 ", "Años de experiencia"),
                                width="100%",
                                padding_y=styles.Size.SMALL.value,
                                gap=styles.Size.DEFAULT.value,
                                flex_wrap="wrap",
                ),
                rx.text("""Software Engineer student with a passion for technology and programming. 
                        I have experience in web development, data analysis, and software engineering. 
                        I am constantly learning and improving my skills to stay up-to-date with the latest technologies 
                        and trends in the industry.""",
                        font_size=styles.Size.MEDIUM.value,
                        color=TextColor.BODY.value,
                        text_align="justify",
                        padding_y=styles.Size.MEDIUM.value,
                        width="100%",
                        ),
                        width="100%",
                        padding_y=styles.Size.SMALL.value,
                )
                ),
                width="100%",
        )