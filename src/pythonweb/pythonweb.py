import reflex as rx
from pythonweb.components.nav_bar import navbar
from pythonweb.views.header.header import header
from pythonweb.views.links.links import links
from pythonweb.components.footer import footer

class State(rx.State):
    pass

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                header(),  
                links(),
                max_width="600px",
                width="100%",
                margin_y="20px",
                direction="column",
                align="center",
                justify="center",
            )
        ),
        footer()
    )

app = rx.App()
app.add_page(index)
