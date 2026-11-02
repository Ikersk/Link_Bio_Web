import reflex as rx
from pythonweb.components import link_button
from pythonweb.components.title import title

def links() -> rx.Component:
    return rx.vstack(
        title("Links"),
        link_button.link_button("Github",
                                "https://github.com/Ikersk"),
        link_button.link_button("LinkedIn",
                                "https://www.linkedin.com/in/iker-echeverria-2b0a1b1a3/"),
        link_button.link_button("Twitter",
                                "https://twitter.com/Ikersk"),
        link_button.link_button("Instagram",
                                "https://www.instagram.com/iker.echeverria/"),
        title("Otros Links"),
        link_button.link_button("Reflex Docs",
                                "https://reflex.dev/docs/"),
        link_button.link_button("Reflex GitHub",
                                "https://github.com/reflex-dev/reflex"),
        link_button.link_button("Reflex Discord",
                                "https://discord.gg/reflex"),
        link_button.link_button("Reflex Twitter",
                                "https://twitter.com/reflex_dev"),
        width="100%"
        )