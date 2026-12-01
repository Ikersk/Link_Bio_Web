import reflex as rx
from pythonweb.components.nav_bar import navbar
from pythonweb.routes import Route
from pythonweb.state.pagestate import PageState
from pythonweb.views.header import header
from pythonweb.views.projects_links import projects_links
from pythonweb.components.footer import footer
import pythonweb.styles.styles as styles
import pythonweb.utils as utils
from pythonweb.components.github_badge import github_badge

@rx.page(
    route=Route.PROJECTS.value,
    title=utils.projects_title, 
    description=utils.projects_description, 
    meta=utils.projects_meta
)
def projects() -> rx.Component:
    return rx.box(
        utils.lang(),
        navbar(),
        rx.center(
            rx.vstack(
                github_badge(),
                header(details=False),  
                projects_links(featured_info=PageState.featured_info),
                max_width=styles.MAX_WIDTH,
                width="100%",
                padding_x=styles.Size.SMALL.value,
                padding_y=styles.Size.MEDIUM.value,
                margin_top=styles.Size.MEDIUM.value,
                gap="8px",
            ),
        ),
        footer(),
        on_mount=[PageState.check_github, PageState.featured_links]
    )