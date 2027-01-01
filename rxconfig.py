import reflex as rx
from reflex_base.plugins.sitemap import SitemapPlugin

config = rx.Config(
    app_name="app",
    plugins=[SitemapPlugin(), rx.plugins.TailwindV4Plugin()],
)
