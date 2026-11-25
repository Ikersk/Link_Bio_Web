import reflex as rx
import pythonweb.styles.styles as styles



def link_button(text: str,url: str,image: str,is_external: bool = True) -> rx.Component:
    return rx.link(
        rx.button(
            rx.grid(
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
                    ),
                    rx.text(
                        url,
                        style=styles.button_body_styles,
                        overflow="hidden",
                        text_overflow="ellipsis",
                        white_space="nowrap",
                        min_width="0",
                    ),
                    spacing="0",
                    margin="0",
                    min_width="0",
                    width="100%",
                ),
                width="100%",
                align="center",
                columns="64px minmax(0, 1fr)",
                column_gap=styles.Size.DEFAULT.value,
            ),
        ),
        href=url,
        is_external=is_external,
        width="100%"
    )
        