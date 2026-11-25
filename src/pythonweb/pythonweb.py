import reflex as rx
import pythonweb.styles.styles as styles
from src.pythonweb.pages.index import index
from src.pythonweb.pages.projects import projects

app = rx.App(
    style=styles.BASE_STYLES,
    stylesheets=styles.STYLESHEETS,
)

