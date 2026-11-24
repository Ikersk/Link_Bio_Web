import reflex as rx
from pythonweb.components.nav_bar import navbar
from pythonweb.views.header import header
from pythonweb.views.links import links
from pythonweb.components.footer import footer
import pythonweb.styles.styles as styles


#class State(rx.State):
#   pass

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                header(),  
                links(),
                max_width=styles.MAX_WIDTH,
                width="100%",
                padding_x=[
                    styles.Size.MEDIUM.value,
                    styles.Size.DEFAULT.value,
                    styles.Size.DEFAULT.value,
                ],
                padding_y=styles.Size.MEDIUM.value,
                margin_top=styles.Size.MEDIUM.value,
            )
        ),
        footer()
    )

app = rx.App(
    style=styles.BASE_STYLES,
    stylesheets=styles.STYLESHEETS,
)
app.add_page(index,
            title="Iker Echeverria - Software Engineer",
            description="Portfolio of Iker Echeverria, a software engineer with experience in web development, machine learning, and data analysis.",
            image="https://iker-web-public.vercel.app/foto.jpeg",
            meta=[
                {"name": "theme_color", "content": "#141414"},
                {"name": "robots", "content": "index, follow"},
                {"property": "og:type", "content": "website"},
                {"property": "og:url", "content": "https://iker-web-public.vercel.app/"},
                {"property": "og:title", "content": "Iker Echeverria - Software Engineer"},
                {"property": "og:description", "content": "Portfolio of Iker Echeverria, a software engineer with experience in web development, machine learning, and data analysis."},
                {"property": "og:site_name", "content": "Iker Echeverria - Software Engineer"},
                {"name": "twitter:card", "content": "summary_large_image"},
                {"name": "twitter:title", "content": "Iker Echeverria - Software Engineer"},
                {"name": "twitter:description", "content": "Portfolio of Iker Echeverria, a software engineer with experience in web development, machine learning, and data analysis."},
                {"name": "twitter:image", "content": "https://iker-web-public.vercel.app/foto.jpeg"},
            ],
            )
