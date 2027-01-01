# FitCheck: AI-powered resume analyzer. Users paste a job description and resume,
# then receive a fit score (1-10), strengths, gaps, and a hiring recommendation via OpenAI.

import reflex as rx
from .components.input_panel import input_panel
from .components.results_panel import results_panel


def index() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            aria_hidden=True,
            class_name="pointer-events-none absolute inset-x-0 top-0 h-[480px] bg-[radial-gradient(ellipse_at_50%_0%,rgba(59,130,246,0.10),transparent_70%)]",
        ),
        rx.el.div(
            rx.el.header(
                rx.el.div(
                    rx.el.span(
                        rx.icon(
                            "check",
                            class_name="size-5 text-blue-400",
                            aria_hidden=True,
                        ),
                        class_name="flex size-9 shrink-0 items-center justify-center rounded-xl border border-blue-400/20 bg-blue-500/10",
                    ),
                    rx.el.span(
                        "FitCheck",
                        class_name="text-lg font-semibold tracking-tight text-slate-50",
                    ),
                    class_name="flex items-center gap-2.5",
                ),
                class_name="mb-10 flex flex-wrap items-center justify-between gap-3 border-b border-[#334155]/70 pb-5",
            ),
            rx.el.div(
                rx.el.h1(
                    "Analyze your fit for a role",
                    class_name="text-[30px] font-semibold leading-tight tracking-tight text-slate-50 md:text-4xl",
                ),
                rx.el.p(
                    "A clearer view of your strengths, gaps, and next steps — tailored to the role.",
                    class_name="mt-3 text-sm leading-relaxed text-slate-400 md:text-base",
                ),
                class_name="mb-8 min-w-0 break-words",
            ),
            rx.el.div(
                input_panel(),
                results_panel(),
                class_name="grid w-full min-w-0 grid-cols-1 items-start gap-6 md:grid-cols-2 lg:grid-cols-[1.15fr_1fr] lg:gap-8",
            ),
            class_name="relative mx-auto w-full min-w-0 max-w-7xl pt-[calc(1.5rem+env(safe-area-inset-top,0px))] pr-[max(1rem,env(safe-area-inset-right,0px))] pb-[calc(1.5rem+env(safe-area-inset-bottom,0px))] pl-[max(1rem,env(safe-area-inset-left,0px))] md:pt-[calc(2rem+env(safe-area-inset-top,0px))] md:pr-[max(2rem,env(safe-area-inset-right,0px))] md:pb-[calc(2rem+env(safe-area-inset-bottom,0px))] md:pl-[max(2rem,env(safe-area-inset-left,0px))]",
        ),
        class_name="relative min-h-dvh w-full min-w-0 bg-[#0f172a] font-['Inter'] text-slate-300",
    )


app = rx.App(
    stylesheets=["/fitcheck.css"],
    head_components=[
        rx.el.meta(
            name="viewport",
            content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content",
        ),
        rx.el.meta(
            name="theme-color",
            content="#0f172a",
            custom_attrs={"media": "(prefers-color-scheme: light)"},
        ),
        rx.el.meta(
            name="theme-color",
            content="#0f172a",
            custom_attrs={"media": "(prefers-color-scheme: dark)"},
        ),
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/", title="FitCheck — AI Resume Analyzer")
