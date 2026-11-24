import reflex as rx
import pythonweb.styles.styles as styles
import pythonweb.styles.colors as colors

def link_icon(url: str, color: str, image: str, alt: str) -> rx.Component:
        return rx.link(
            rx.image(
                src=image,
                alt=alt,
                height=styles.Size.LARGE.value,
                width=styles.Size.LARGE.value,
                color=color,
            ),
            href=url,
            is_external=True,
            aria_label=f"Visitar {alt}",
        )