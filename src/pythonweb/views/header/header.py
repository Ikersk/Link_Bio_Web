import reflex as rx

def header() -> rx.Component:
    return rx.vstack(
            rx.avatar(fallback="IE"),
            rx.text("Iker Echeverria", size="6", font_weight="bold"),
            rx.text("Software Engineer", size="2", color="gray"),
            justify="center",
            align="center",
        )