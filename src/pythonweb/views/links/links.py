import reflex as rx
from pythonweb.components import link_button

def links() -> rx.Component:
    return rx.vstack(
        link_button.link_button("Github","https://github.com/Ikersk"),
        link_button.link_button("LinkedIn","https://www.linkedin.com/in/iker-echeverria-2b0a1b1a3/"),
        link_button.link_button("Twitter","https://twitter.com/Ikersk"),
        link_button.link_button("Instagram","https://www.instagram.com/iker.echeverria/"),
        )