import reflex as rx

class AntFloatButton(rx.Component):
    """Ant Design Button component."""
    library = "antd"
    tag = "FloatButton"
    icon: rx.Var[rx.Component]
    href: rx.Var[str]

antfloatbutton = AntFloatButton.create