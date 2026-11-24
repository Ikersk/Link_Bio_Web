import reflex as rx
from pythonweb.components.nav_bar import navbar
from pythonweb.views.header.header import header
from pythonweb.views.links.links import links
from pythonweb.components.footer import footer
import pythonweb.styles.styles as styles


class State(rx.State):
    pass

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                header(),  
                links(),
                max_width=styles.MAX_WIDTH,
                margin_top=styles.Size.MEDIUM.value,
            )
        ),
        footer()
    )

app = rx.App(
    style=styles.BASE_STYLES,
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&family=Montserrat:wght@400;700&family=Poppins:wght@400;500;600;700&display=swap"
    ],
)
app.add_page(index,
              title="Iker Echeverria - Software Engineer",
              description="Portfolio of Iker Echeverria, a software engineer with experience in web development, machine learning, and data analysis.",
              image="https://ikerech.com/static/media/foto.1e3f4b2c.jpeg",
              )
