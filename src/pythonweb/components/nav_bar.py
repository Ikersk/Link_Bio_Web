import reflex as rx

def navbar() -> rx.Component:
    return rx.hstack(
        rx.text("Hola Mundo", size="6", font_weight="bold"),
        position="sticky",
        bg="indigo",
        padding_x="16px",
        padding_y="8px",
        z_index="999"
    )