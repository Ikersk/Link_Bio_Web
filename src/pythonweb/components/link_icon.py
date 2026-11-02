import reflex as rx
import pythonweb.styles.styles as styles

def link_icon(url: str) -> rx.Component:
        return rx.link(
            rx.icon(
                tag="link",
                height=styles.Size.DEFAULT.value,
                width=styles.Size.DEFAULT.value,
            ),
            href=url,
            is_external=True,
        )