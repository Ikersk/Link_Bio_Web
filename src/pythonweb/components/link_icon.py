import reflex as rx
import pythonweb.styles.styles as styles
import pythonweb.styles.colors as colors

def link_icon(url: str, color: str) -> rx.Component:
        return rx.link(
            rx.icon(
                tag="link",
                height=styles.Size.MEDIUM.value,
                width=styles.Size.MEDIUM.value,
                color=color,
            ),
            href=url,
            is_external=True,
        )