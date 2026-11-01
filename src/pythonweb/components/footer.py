import reflex as rx
import datetime
def footer() -> rx.Component:
    return rx.hstack(
        rx.image(src="favicon.ico", box_size="50px"),
        rx.text(f"© {datetime.datetime.now().year} Iker Echeverria. All rights reserved.", size="4", color="gray"),
    )