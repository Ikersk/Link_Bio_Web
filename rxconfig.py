import reflex as rx

config = rx.Config(
    app_name="pythonweb",
    show_built_with_reflex=False,
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ],
    cors_allowed_origins=["https://iker-web-public.vercel.app"] # Conexion permitida al frontend de Vercel
)