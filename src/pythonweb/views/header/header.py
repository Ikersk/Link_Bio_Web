import reflex as rx
import pythonweb.styles.styles as styles
from pythonweb.components.link_icon import link_icon

def header() -> rx.Component:
    return rx.vstack(
                rx.hstack(
                        rx.avatar(fallback="IE"),
                        rx.vstack(
                                rx.text("Iker Echeverria", 
                                        font_size=styles.Size.LARGE.value, 
                                        font_weight="bold"),
                                rx.text("Software Engineer",),
                                rx.hstack(
                                link_icon("https://www.linkedin.com/in/iker-echeverria/"),
                                link_icon("https://github.com/iker-echeverria"),
                                link_icon("https://www.instagram.com/iker.echeverria/"),
                                link_icon("https://twitter.com/Ikersk"),
                                ),
                        ),
                ),
                rx.text("""Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                    consectetur adipiscing elitSoftware Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                    consectetur adipiscing elit. Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                    consectetur adipiscing elit. Software Engineer lorem ipsum dolor sit amet, consectetur adipiscing elit lorem ipsum dolor sit amet, 
                    consectetur adipiscing elit""",
                    size="2", 
                    color="gray"),
                spacing="5",
)