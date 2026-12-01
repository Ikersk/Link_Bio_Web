import reflex as rx
from pythonweb.state.pagestate import PageState
from pythonweb.styles import colors, styles
from pythonweb.styles.fonts import FontWeight


def github_badge() -> rx.Component:
    return rx.link(
        rx.hstack(
            rx.box(
                width=styles.Size.SMALL.value,
                height=styles.Size.SMALL.value,
                border_radius="50%",
                background_color=rx.cond(
                    PageState.github_status.is_active,
                    colors.Color.PRIMARY.value,
                    colors.Color.SECONDARY.value,
                ),
                flex_shrink="0",
                class_name=rx.cond(
                    PageState.github_status.is_active,
                    "blink",
                    "",
                )
            ),
            rx.text(
                PageState.github_status.label,
                font_size="0.9em",
                font_weight=FontWeight.MEDIUM.value,
                color=colors.TextColor.BODY.value,
            ),
            align="center",
            spacing="2",
        ),
        href=PageState.github_status.repo_url,
        is_external=True,
        padding_x=styles.Size.SMALL.value,
        padding_y=styles.Size.SMALL.value,
        border_radius=styles.Size.MEDIUM.value,
        border="2px solid",
        border_color=rx.cond(
            PageState.github_status.is_active,
            colors.Color.PRIMARY.value,
            colors.Color.SECONDARY.value,
        ),
        background_color=colors.Color.CONTENT.value,
        color=colors.TextColor.BODY.value,
        text_decoration="none",
        width="22%",
    )