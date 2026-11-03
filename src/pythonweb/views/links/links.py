import reflex as rx
from pythonweb.components import link_button
from pythonweb.components.title import title

def links() -> rx.Component:
    return rx.vstack(
        title("Links"),
        link_button.link_button("Github",
                                "https://github.com/Ikersk"),
        link_button.link_button("LinkedIn",
                                "https://www.linkedin.com/in/iker-echeverr%C3%ADa/"),
        link_button.link_button("X",
                                "https://x.com/_Soulkun"),
        link_button.link_button("Instagram",
                                "https://www.instagram.com/ikerech/"),
        title("Otros Links"),
        link_button.link_button("Reflex Docs",
                                "https://reflex.dev/docs/"),
        link_button.link_button("Reflex GitHub",
                                "https://github.com/reflex-dev/reflex"),
        title("Contactos"),
        link_button.link_button("Email",
                                "mailto:iker.echeverria@gmail.com"),
        link_button.link_button("WhatsApp",
                                "https://wa.me/34600000000"),
        width="100%",
        spacing="5",
        )