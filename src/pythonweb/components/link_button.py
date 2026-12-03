import reflex as rx
import pythonweb.styles.styles as styles
from pythonweb.styles.colors import Color


def link_button(
    text: str,
    url: str,
    image: str,
    is_external: bool = True,
    preview_image: str | None = None,
) -> rx.Component:
    button_content = rx.grid(
        rx.image(
            src=image,
            alt=f"Icono de {text}",
            height=styles.Size.EXXXTRA_LARGE.value,
            width=styles.Size.EXXXTRA_LARGE.value,
            flex_shrink="0",
        ),
        rx.vstack(
            rx.text(
                text,
                style=styles.button_title_styles,
                overflow_wrap="anywhere",
                word_break="break-word",
                min_width="0",
                text_align="center" if preview_image is not None else "left",
            ),
            spacing="0",
            margin="0",
            min_width="0",
            width="100%",
            align="center" if preview_image is not None else "start",
        ),
        width="100%",
        align="center",
        columns="64px minmax(0, 1fr)",
        column_gap=styles.Size.DEFAULT.value,
    )

    if preview_image is not None:
        button = rx.vstack(
            rx.image(
                src=preview_image,
                alt=f"Imagen de {text}",
                width="100%",
                aspect_ratio="16 / 9",
                object_fit="cover",
                border_radius="20px 20px 0 0",
                border="2px solid",
                border_color=Color.PRIMARY.value,
            ),
            rx.button(
                button_content,
                height="6rem",
                border_radius="0 0 1em 1em",
            ),
            width="100%",
            spacing="0",
        )
    else:
        button = rx.button(button_content)

    return rx.link(
        button,
        href=url,
        is_external=is_external,
        width="100%",
    )