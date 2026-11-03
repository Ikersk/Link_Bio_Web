import reflex as rx
import pythonweb.styles.styles as styles
from pythonweb.components.link_icon import link_icon
from pythonweb.components.info_text import info_text
from pythonweb.styles.colors import TextColor
import pythonweb.styles.colors as style

def header() -> rx.Component:
    return rx.vstack(
                rx.hstack(
                        rx.avatar(fallback="IE",
                                  size="8",
                                  variant="solid",
                                  color_scheme="teal",
                                  radius="large",
                                  ),
                        rx.vstack(
                                rx.text("Iker Echeverria", 
                                        font_size=styles.Size.LARGE.value, 
                                        font_weight="bold"),
                                rx.text("Software Engineer",),
                                rx.hstack(
                                link_icon("https://www.linkedin.com/in/iker-echeverria/", style.Color.PRIMARY.value),
                                link_icon("https://github.com/iker-echeverria", style.Color.PRIMARY.value),
                                link_icon("https://www.instagram.com/iker.echeverria/", style.Color.PRIMARY.value),
                                link_icon("https://twitter.com/Ikersk", style.Color.PRIMARY.value),
                                spacing="2",
                            ),
                            spacing="2",
                        ),
                        spacing="5",
                ),
                rx.flex(info_text("+2 ", "Anos de experiencia"),
                        rx.spacer(),
                        info_text("+2 ", "Anos de experiencia"),
                        rx.spacer(),
                        info_text("+2 ", "Anos de experiencia"),
                        width="100%"
                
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
            )