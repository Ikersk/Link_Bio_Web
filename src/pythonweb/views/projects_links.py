import reflex as rx
from pythonweb.components.link_button import link_button
from pythonweb.components.title import title
from pythonweb.models.featured import Featured


def projects_links(featured_info: list[Featured]) -> rx.Component:
    return rx.vstack(
        title("Projectos"),
        rx.grid(
            rx.foreach(
                featured_info,
                lambda project: link_button(
                    project.title,
                    project.url,
                    "folder.svg",
                    preview_image=project.image,
                ),
            ),
            width="100%",
            height="100%",
            spacing="5",
            columns=rx.breakpoints(initial="1", sm="2"),
        ),
        align="center",
        width="100%",
    )