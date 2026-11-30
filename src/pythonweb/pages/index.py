import reflex as rx
from pythonweb.components.nav_bar import navbar
from pythonweb.state.pagestate import PageState
from pythonweb.views.header import header
from pythonweb.views.links import links
from pythonweb.components.footer import footer
import pythonweb.styles.styles as styles
import pythonweb.utils as utils
from pythonweb.routes import Route
from pythonweb.components.github_badge import github_badge

class IndexState(rx.State):
    pass


@rx.page(
    route=Route.INDEX.value,
    title=utils.index_title, 
    description=utils.index_description, 
    meta=utils.index_meta
)
def index() -> rx.Component:
    return rx.box(
        utils.lang(),
        navbar(),
        rx.center(
            rx.vstack(
                github_badge(),
                header(),  
                links(),
                max_width=styles.MAX_WIDTH,
                width="100%",
                padding_x=styles.Size.SMALL.value,
                padding_y=styles.Size.MEDIUM.value,
                margin_top=styles.Size.MEDIUM.value,
                gap="8px",
            )
        ),
        footer(),
        width="100%",
        height="100%",
        on_mount=PageState.check_github
    )