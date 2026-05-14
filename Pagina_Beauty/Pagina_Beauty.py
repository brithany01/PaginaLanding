import reflex as rx

# ──────────────────────────────────────────
#  ESTILOS GLOBALES
# ──────────────────────────────────────────
PINK       = "#E8A4A4"
PINK_LIGHT = "#F5E6E6"
PINK_DARK  = "#C97C7C"
GOLD       = "#C9A96E"
TEXT_DARK  = "#2D2D2D"
TEXT_MED   = "#666666"
TEXT_LIGHT = "#999999"
WHITE      = "#FFFFFF"

FONT_TITLE = "Playfair Display"
FONT_BODY  = "DM Sans"

GOOGLE_FONTS = "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&display=swap"

# ──────────────────────────────────────────
#  STATE
# ──────────────────────────────────────────
class State(rx.State):
    current_page: str = "home"
    cart_count: int = 0

    def go_to(self, page: str):
        self.current_page = page

    def add_to_cart(self):
        self.cart_count += 1


# ──────────────────────────────────────────
#  DATOS
# ──────────────────────────────────────────
NAV_LINKS = [
    ("Shop Now", "shop"),
    ("Skin Tools", "skin"),
    ("Science",   "science"),
    ("History",   "history"),
]

PRODUCTS = [
    {"name": "Lip Shades",    "price": "$32.00", "old": "$40.00", "img": "Primera.png"},
    {"name": "Foundation",    "price": "$48.00", "old": "$60.00", "img": "Segunda.png"},
    {"name": "Bronzer Mixes", "price": "$28.00", "old": "$35.00", "img": "Tercera.png"},
    {"name": "Powder Base",   "price": "$36.00", "old": "$45.00", "img": "cuarta.png"},
    {"name": "Skin Raine",    "price": "$52.00", "old": "$65.00", "img": "quinta.png"},
]

BLOG_POSTS = [
    {
        "tag": "SKINCARE",
        "title": "Nunc Dapibus",
        "desc": "Etiam sit amet orci eget eros faucibus tincidunt. Duis leo sed faucibus orci luctus et ultrices.",
        "link": "Read More →",
        "img": "antepenultima.png",
    },
    {
        "tag": "MAKEUP TIPS",
        "title": "Morbi Malesuada",
        "desc": "Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae.",
        "link": "Read More →",
        "img": "penultima.png",
    },
    {
        "tag": "BEAUTY GUIDE",
        "title": "Beauty Caninas",
        "desc": "Nullam varius, turpis molestie dictum semper, quam quam congue eros, sit amet condimentum.",
        "link": "Read More →",
        "img": "ultima.png",
    },
]

# ──────────────────────────────────────────
#  COMPONENTES
# ──────────────────────────────────────────

def topbar() -> rx.Component:
    return rx.box(
        rx.center(
            rx.text(
                "Same Day Guaranteed Fastest Shipping",
                font_family=FONT_BODY,
                font_size="12px",
                color=WHITE,
                letter_spacing="0.05em",
            )
        ),
        background=PINK_DARK,
        width="100%",
        padding_y="8px",
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.hstack(
            # Logo
            rx.vstack(
                rx.heading(
                    "BEAUTY·",
                    font_family=FONT_TITLE,
                    font_size="28px",
                    font_weight="700",
                    color=TEXT_DARK,
                    letter_spacing="0.05em",
                ),
                rx.text(
                    "YOUR BRAND",
                    font_family=FONT_BODY,
                    font_size="9px",
                    color=TEXT_LIGHT,
                    letter_spacing="0.2em",
                ),
                spacing="0",
                align_items="flex-start",
            ),
            rx.spacer(),
            # Nav links
            rx.hstack(
                *[
                    rx.button(
                        link[0],
                        on_click=State.go_to(link[1]),
                        variant="ghost",
                        font_family=FONT_BODY,
                        font_size="14px",
                        color=TEXT_MED,
                        font_weight="400",
                        _hover={"color": PINK_DARK, "text_decoration": "underline"},
                        cursor="pointer",
                        padding_x="14px",
                    )
                    for link in NAV_LINKS
                ],
                spacing="0",
            ),
            rx.spacer(),
            # Icons + CTA
            rx.hstack(
                rx.icon("user", color=TEXT_MED, size=20),
                rx.box(
                    rx.icon("shopping-bag", color=TEXT_MED, size=20),
                    rx.cond(
                        State.cart_count > 0,
                        rx.box(
                            rx.text(
                                State.cart_count.to_string(),
                                font_size="9px",
                                color=WHITE,
                                font_family=FONT_BODY,
                            ),
                            position="absolute",
                            top="-6px",
                            right="-6px",
                            background=PINK_DARK,
                            border_radius="50%",
                            width="16px",
                            height="16px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                    ),
                    position="relative",
                    cursor="pointer",
                ),
                rx.button(
                    "BUY NOW",
                    on_click=State.go_to("shop"),
                    background=PINK_DARK,
                    color=WHITE,
                    font_family=FONT_BODY,
                    font_size="12px",
                    font_weight="600",
                    letter_spacing="0.08em",
                    padding_x="24px",
                    padding_y="10px",
                    border_radius="25px",
                    _hover={"background": "#B86B6B", "transform": "translateY(-1px)"},
                    transition="all 0.2s",
                    cursor="pointer",
                ),
                spacing="4",
                align_items="center",
            ),
            width="100%",
            align_items="center",
            padding_x="60px",
        ),
        background=WHITE,
        padding_y="18px",
        box_shadow="0 1px 8px rgba(0,0,0,0.06)",
        position="sticky",
        top="0",
        z_index="100",
        width="100%",
    )


def hero_section() -> rx.Component:
    return rx.box(
        # Imagen completa sin recorte — se adapta a su altura natural
        rx.image(
            src="/Home Page.png",
            width="100%",
            display="block",
            position="relative",
            z_index="0",
        ),
        # Overlay degradado encima de la imagen
        rx.box(
            position="absolute",
            top="0",
            left="0",
            width="100%",
            height="100%",
            background="linear-gradient(90deg, rgba(255,240,238,0.82) 0%, rgba(255,240,238,0.45) 50%, rgba(255,240,238,0.0) 100%)",
            z_index="1",
        ),
        # Contenido sobre la imagen
        rx.box(
            rx.vstack(
                rx.text(
                    "+ NUEVA COLECCIÓN",
                    font_family=FONT_BODY,
                    font_size="11px",
                    color=PINK_DARK,
                    letter_spacing="0.2em",
                    font_weight="600",
                ),
                rx.heading(
                    "Brilla como",
                    rx.text.span("¡Nunca antes!", display="block"),
                    font_family=FONT_TITLE,
                    font_size="clamp(36px, 5vw, 58px)",
                    font_weight="700",
                    color=TEXT_DARK,
                    line_height="1.15",
                ),
                rx.button(
                    "COMPRA AHORA",
                    on_click=State.go_to("shop"),
                    background=PINK,
                    color=WHITE,
                    font_family=FONT_BODY,
                    font_size="13px",
                    font_weight="600",
                    letter_spacing="0.1em",
                    padding_x="36px",
                    padding_y="14px",
                    border_radius="30px",
                    _hover={
                        "background": PINK_DARK,
                        "transform": "translateY(-2px)",
                        "box_shadow": "0 8px 20px rgba(201,124,124,0.4)",
                    },
                    transition="all 0.25s",
                    cursor="pointer",
                    margin_top="8px",
                ),
                spacing="5",
                align_items="flex-start",
            ),
            position="absolute",
            left="80px",
            top="50%",
            transform="translateY(-50%)",
            z_index="2",
            max_width="460px",
        ),
        position="relative",
        width="100%",
        # Sin height fijo — la caja crece con la imagen
    )


def product_card(p: dict) -> rx.Component:
    return rx.vstack(
        # Imagen real del producto
        rx.box(
            rx.image(
                src=f"/{p['img']}",
                width="100%",
                height="180px",
                object_fit="cover",
            ),
            width="100%",
            height="180px",
            border_radius="12px",
            overflow="hidden",
            background=PINK_LIGHT,
        ),
        rx.vstack(
            rx.text(
                p["name"],
                font_family=FONT_BODY,
                font_weight="600",
                font_size="14px",
                color=TEXT_DARK,
            ),
            rx.hstack(
                rx.text(
                    p["price"],
                    font_family=FONT_BODY,
                    font_size="13px",
                    color=PINK_DARK,
                    font_weight="600",
                ),
                rx.text(
                    p["old"],
                    font_family=FONT_BODY,
                    font_size="12px",
                    color=TEXT_LIGHT,
                    text_decoration="line-through",
                ),
            ),
            rx.button(
                "Add to cart",
                on_click=State.add_to_cart,
                variant="ghost",
                font_family=FONT_BODY,
                font_size="11px",
                color=TEXT_MED,
                padding_x="0",
                _hover={"color": PINK_DARK},
                cursor="pointer",
            ),
            spacing="1",
            align_items="flex-start",
            padding_x="4px",
        ),
        spacing="3",
        align_items="stretch",
        width="190px",
        padding="12px",
        background=WHITE,
        border_radius="16px",
        box_shadow="0 2px 16px rgba(0,0,0,0.07)",
        _hover={
            "box_shadow": "0 6px 24px rgba(201,124,124,0.2)",
            "transform": "translateY(-4px)",
        },
        transition="all 0.25s",
    )


def featured_products() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading(
                "Featured Product",
                font_family=FONT_TITLE,
                font_size="28px",
                font_weight="700",
                color=TEXT_DARK,
                margin_bottom="24px",
            ),
            rx.hstack(
                *[product_card(p) for p in PRODUCTS],
                spacing="6",
                justify="center",
                flex_wrap="wrap",
            ),
            align_items="center",
            width="100%",
        ),
        padding_y="60px",
        padding_x="60px",
        background=WHITE,
    )


def sale_banner() -> rx.Component:
    return rx.box(
        rx.hstack(
            # Texto izquierdo
            rx.vstack(
                rx.heading(
                    "Spring Beauty Sale",
                    font_family=FONT_TITLE,
                    font_size="clamp(26px, 3vw, 40px)",
                    font_weight="700",
                    color=TEXT_DARK,
                ),
                rx.heading(
                    "Up to 40% Off",
                    font_family=FONT_TITLE,
                    font_size="clamp(26px, 3vw, 40px)",
                    font_weight="700",
                    color=TEXT_DARK,
                ),
                rx.text(
                    "Discover our exclusive spring collection. Limited time offer on all skincare and makeup essentials. Don't miss out on these amazing deals.",
                    font_family=FONT_BODY,
                    font_size="13px",
                    color=TEXT_MED,
                    max_width="380px",
                    line_height="1.7",
                ),
                rx.hstack(
                    rx.button(
                        "SHOP NOW",
                        on_click=State.go_to("shop"),
                        background=PINK_DARK,
                        color=WHITE,
                        font_family=FONT_BODY,
                        font_size="12px",
                        font_weight="600",
                        letter_spacing="0.08em",
                        padding_x="32px",
                        padding_y="13px",
                        border_radius="28px",
                        _hover={"background": "#B86B6B", "transform": "translateY(-1px)"},
                        transition="all 0.2s",
                        cursor="pointer",
                    ),
                    rx.button(
                        "LEARN MORE",
                        on_click=State.go_to("science"),
                        variant="outline",
                        border_color=PINK_DARK,
                        color=PINK_DARK,
                        font_family=FONT_BODY,
                        font_size="12px",
                        font_weight="600",
                        letter_spacing="0.08em",
                        padding_x="32px",
                        padding_y="13px",
                        border_radius="28px",
                        _hover={"background": PINK_LIGHT},
                        transition="all 0.2s",
                        cursor="pointer",
                    ),
                    spacing="4",
                    margin_top="8px",
                ),
                spacing="4",
                align_items="flex-start",
                max_width="480px",
            ),
            rx.spacer(),
            # Imagen derecha del banner de venta
            rx.box(
                rx.image(
                    src="/Second page.png",
                    height="320px",
                    object_fit="contain",
                ),
                padding_right="40px",
            ),
            width="100%",
            align_items="center",
            padding_x="80px",
            padding_y="60px",
        ),
        background=f"linear-gradient(135deg, #FBF0EE 0%, {PINK_LIGHT} 100%)",
    )


def blog_card(post: dict) -> rx.Component:
    return rx.vstack(
        # Imagen real del blog
        rx.box(
            rx.image(
                src=f"/{post['img']}",
                width="100%",
                height="200px",
                object_fit="cover",
            ),
            width="100%",
            height="200px",
            overflow="hidden",
            border_radius="12px 12px 0 0",
        ),
        rx.vstack(
            rx.text(
                post["tag"],
                font_family=FONT_BODY,
                font_size="10px",
                color=PINK_DARK,
                letter_spacing="0.15em",
                font_weight="600",
            ),
            rx.heading(
                post["title"],
                font_family=FONT_TITLE,
                font_size="18px",
                font_weight="600",
                color=TEXT_DARK,
            ),
            rx.text(
                post["desc"],
                font_family=FONT_BODY,
                font_size="13px",
                color=TEXT_MED,
                line_height="1.7",
            ),
            rx.button(
                post["link"],
                on_click=State.go_to("history"),
                variant="ghost",
                font_family=FONT_BODY,
                font_size="12px",
                color=PINK_DARK,
                font_weight="600",
                padding_x="0",
                _hover={"color": PINK_DARK, "text_decoration": "underline"},
                cursor="pointer",
            ),
            spacing="2",
            align_items="flex-start",
            padding="20px",
        ),
        spacing="0",
        align_items="stretch",
        background=WHITE,
        border_radius="14px",
        box_shadow="0 2px 16px rgba(0,0,0,0.07)",
        _hover={
            "box_shadow": "0 8px 28px rgba(201,124,124,0.18)",
            "transform": "translateY(-4px)",
        },
        transition="all 0.25s",
        width="300px",
        overflow="hidden",
    )


def blog_section() -> rx.Component:
    return rx.box(
        rx.hstack(
            *[blog_card(p) for p in BLOG_POSTS],
            spacing="6",
            justify="center",
            flex_wrap="wrap",
        ),
        padding_y="60px",
        padding_x="60px",
        background=WHITE,
    )


def footer() -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.heading(
                    "BEAUTY·",
                    font_family=FONT_TITLE,
                    font_size="20px",
                    color=TEXT_DARK,
                    font_weight="700",
                ),
                rx.text("Newsletter", font_family=FONT_BODY, font_size="12px", color=TEXT_MED),
                rx.text("Receive News", font_family=FONT_BODY, font_size="12px", color=TEXT_MED),
                spacing="2",
                align_items="flex-start",
                min_width="160px",
            ),
            rx.vstack(
                rx.text("Newsletter", font_family=FONT_BODY, font_size="12px", color=TEXT_MED),
                rx.text("Welcome Advisor", font_family=FONT_BODY, font_size="12px", color=TEXT_MED),
                spacing="2",
                align_items="flex-start",
                min_width="160px",
            ),
            rx.spacer(),
            rx.hstack(
                *[
                    rx.box(
                        rx.icon(icon, color=TEXT_MED, size=16),
                        padding="8px",
                        border_radius="50%",
                        border="1px solid #E0E0E0",
                        cursor="pointer",
                        _hover={"background": PINK_LIGHT, "border_color": PINK},
                        transition="all 0.2s",
                    )
                    for icon in ["facebook", "twitter", "instagram", "youtube", "send"]
                ],
                spacing="2",
            ),
            width="100%",
            align_items="center",
            padding_x="80px",
        ),
        background=PINK_LIGHT,
        padding_y="40px",
    )


# ──────────────────────────────────────────
#  PÁGINAS SECUNDARIAS
# ──────────────────────────────────────────

def page_placeholder(title: str, description: str) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.button(
                "← Back to Home",
                on_click=State.go_to("home"),
                variant="ghost",
                color=PINK_DARK,
                font_family=FONT_BODY,
                cursor="pointer",
                margin_bottom="20px",
            ),
            rx.icon("sparkles", color=PINK, size=64),
            rx.heading(
                title,
                font_family=FONT_TITLE,
                font_size="36px",
                color=TEXT_DARK,
                text_align="center",
            ),
            rx.text(
                description,
                font_family=FONT_BODY,
                font_size="16px",
                color=TEXT_MED,
                text_align="center",
                max_width="500px",
            ),
            rx.button(
                "Explore Products →",
                on_click=State.go_to("shop"),
                background=PINK_DARK,
                color=WHITE,
                font_family=FONT_BODY,
                font_size="14px",
                padding_x="32px",
                padding_y="14px",
                border_radius="28px",
                _hover={"background": "#B86B6B"},
                cursor="pointer",
                margin_top="16px",
            ),
            spacing="5",
            align_items="center",
            justify="center",
        ),
        min_height="70vh",
        display="flex",
        align_items="center",
        justify_content="center",
        background=f"linear-gradient(135deg, {PINK_LIGHT} 0%, #FFF5F4 100%)",
    )


# ──────────────────────────────────────────
#  LAYOUT PRINCIPAL
# ──────────────────────────────────────────

def layout() -> rx.Component:
    return rx.box(
        rx.html(f'<link href="{GOOGLE_FONTS}" rel="stylesheet">'),
        topbar(),
        navbar(),

        rx.cond(
            State.current_page == "home",
            rx.box(
                hero_section(),
                featured_products(),
                sale_banner(),
                blog_section(),
                footer(),
            ),
            rx.cond(
                State.current_page == "shop",
                rx.box(
                    page_placeholder(
                        "Shop Our Collection",
                        "Discover all our premium beauty products, from skincare to makeup. Curated with love for your glow.",
                    ),
                    footer(),
                ),
                rx.cond(
                    State.current_page == "skin",
                    rx.box(
                        page_placeholder(
                            "Skin Tools",
                            "Professional-grade skincare tools to enhance your beauty routine and elevate your results.",
                        ),
                        footer(),
                    ),
                    rx.cond(
                        State.current_page == "science",
                        rx.box(
                            page_placeholder(
                                "The Science Behind Beauty",
                                "Learn about the innovative formulas and cutting-edge research that power every product we create.",
                            ),
                            footer(),
                        ),
                        rx.box(
                            page_placeholder(
                                "Our History",
                                "From humble beginnings to a global beauty brand — the story of passion, innovation, and glow.",
                            ),
                            footer(),
                        ),
                    ),
                ),
            ),
        ),

        width="100%",
        min_height="100vh",
        background=WHITE,
        font_family=FONT_BODY,
    )


# ──────────────────────────────────────────
#  APP
# ──────────────────────────────────────────

app = rx.App(
    stylesheets=[GOOGLE_FONTS],
    style={
        "font_family": FONT_BODY,
    },
)

app.add_page(
    layout,
    route="/",
    title="Beauty · Your Brand",
    description="Premium beauty products for your glow.",
)
