import reflex as rx
from pythonweb.components.link_button import link_button
from pythonweb.components.title import title
from pythonweb.routes import Route
from pythonweb import constants as const

def links() -> rx.Component:
    return rx.vstack(
        
        title("Projectos"),
        link_button("Projectos",
            Route.PROJECTS.value,
            "folder.svg",
            is_external=False
        ),
        
        title("Links"),
        link_button(
            "Github",
            const.GITHUB,
            "github.svg",
        ),
        link_button(
            "LinkedIn",
            const.LINKEDIN,
            "linkedin.svg",
        ),
        link_button(
            "X",
            const.XTWITTER,
            "twtter.svg",
        ),
        link_button(
            "Instagram",
            const.INSTAGRAM,
            "instagram.svg",
        ),
        
        title("Otros Links"),
        link_button(
            "Reflex Docs",
            const.REFLEX_DOCS,
            "doc.svg",
        ),
        link_button(
            "Reflex GitHub",
            const.REFLEX_GITHUB,
            "github.svg",
        ),
        
        title("Contactos"),
        link_button(
            "Email",
            const.EMAIL,
            "email.svg",
        ),
        link_button(
            "WhatsApp",
            const.WHATSAPP,
            "whatsapp.svg",
        ),
        width="100%",
        spacing="3",
        )