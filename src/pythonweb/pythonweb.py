import reflex as rx
import pythonweb.styles.styles as styles
from src.pythonweb.pages.index import index
from src.pythonweb.pages.projects import projects
from pythonweb.api.api import hello, fastapi_app

app = rx.App(
    api_transformer=fastapi_app,
    style=styles.BASE_STYLES,
    stylesheets=styles.STYLESHEETS,
    head_components=[
        # 1. Carga la librería externa de Google Tag (gtag.js)
        rx.script(
            src=f"https://www.googletagmanager.com/gtag/js?id=G-M6S6S2LWKT",
            async_=True,
        ),
        # 2. Inicializa el dataLayer y configura tu propiedad
        rx.script(
            f"""
            window.dataLayer = window.dataLayer || [];
            function gtag(){{dataLayer.push(arguments);}}
            gtag('js', new Date());
            gtag('config', 'G-M6S6S2LWKT');
            """
        ),
    ],
)

