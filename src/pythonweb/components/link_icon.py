import reflex as rx
import pythonweb.styles.styles as styles
import pythonweb.styles.colors as colors

def link_icon(url: str, color: str, image: str) -> rx.Component:
        return rx.link(
            rx.image(
                src=image,
                height=styles.Size.LARGE.value,
                width=styles.Size.LARGE.value,
                color=color,
            ),
            href=url,
            is_external=True,
        )