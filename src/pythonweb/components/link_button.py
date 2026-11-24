import reflex as rx
import pythonweb.styles.styles as styles


def link_button(text: str,url: str,image: str) -> rx.Component:
    return rx.link(
        rx.button(
            rx.hstack(
                rx.image(
                    src=image,
                    height=styles.Size.EXXXTRA_LARGE.value,
                    width=styles.Size.EXXXTRA_LARGE.value,
                ),
                rx.vstack(
                    rx.text(text,style=styles.button_title_styles),
                    rx.text(url,style=styles.button_body_styles),
                    spacing="0",
                    margin = "0"
                ),
                width="100%",
                align="center",
                spacing="4"
            ),
        ),
        href=url,
        is_external=True,
        width="100%"
    )
        