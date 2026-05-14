import reflex as rx

config = rx.Config(
    app_name="Pagina_Beauty",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)