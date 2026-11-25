import reflex as rx
from pythonweb.components.link_button import link_button
from pythonweb.components.title import title
from pythonweb import constants as const

def projects_links() -> rx.Component:
    return rx.vstack(
        title("Projectos"),
        link_button(
            "Gestor de contraseñas Zero-Knowledge",
            const.PROJECT_PASSWORD_MANAGER,
            "folder.svg",
        ),
        link_button(
            "Web Crawler",
            const.PROJECT_WEB_CRAWLER,
            "folder.svg",
        ),
        link_button(
            "Boot AI Agent",
            const.PROJECT_BOOT_AI_AGENT,
            "folder.svg",
        ),
        link_button(
            "Asteroids",
            const.PROJECT_ASTEROIDS,
            "folder.svg",
        ),
        width="100%",
        spacing="3",
        
        )