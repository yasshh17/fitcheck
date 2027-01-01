import reflex as rx
from app.states.fitcheck_state import FitCheckState


def strengths_item(strength: str) -> rx.Component:
    return rx.el.li(
        rx.icon(
            "check",
            class_name="mt-1 size-4 shrink-0 text-green-400",
            aria_hidden=True,
        ),
        rx.el.span(
            rx.cond(
                strength.strip() != "",
                strength,
                rx.el.span(
                    "Empty item returned by the analysis.",
                    class_name="text-sm italic text-slate-400",
                ),
            ),
            dir="auto",
            class_name="min-w-0 flex-1 whitespace-pre-wrap break-words text-slate-200 [overflow-wrap:anywhere]",
        ),
        class_name="flex min-w-0 items-start gap-3 text-sm leading-relaxed",
    )


def gaps_item(gap: str) -> rx.Component:
    return rx.el.li(
        rx.icon(
            "target",
            class_name="mt-1 size-4 shrink-0 text-amber-400",
            aria_hidden=True,
        ),
        rx.el.span(
            rx.cond(
                gap.strip() != "",
                gap,
                rx.el.span(
                    "Empty item returned by the analysis.",
                    class_name="text-sm italic text-slate-400",
                ),
            ),
            dir="auto",
            class_name="min-w-0 flex-1 whitespace-pre-wrap break-words text-slate-200 [overflow-wrap:anywhere]",
        ),
        class_name="flex min-w-0 items-start gap-3 text-sm leading-relaxed",
    )


def empty_results() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "file-search",
                class_name="size-7 text-slate-300",
                aria_hidden=True,
            ),
            class_name="mb-5 flex size-16 shrink-0 items-center justify-center rounded-full bg-slate-700/40",
        ),
        rx.el.h3(
            "Your fit analysis will appear here",
            class_name="text-center text-lg font-semibold leading-relaxed text-slate-200",
        ),
        rx.el.p(
            "Add your inputs to see how your experience aligns with the role.",
            class_name="mt-3 text-center text-sm leading-relaxed text-slate-400",
        ),
        rx.el.div(
            rx.foreach(
                ["Fit score", "Strengths", "Gaps"],
                lambda label: rx.el.span(
                    label,
                    class_name="w-fit rounded-full border border-[#334155] bg-slate-800 px-3 py-1.5 text-xs text-slate-300",
                ),
            ),
            class_name="mt-6 flex flex-wrap justify-center gap-2",
        ),
        class_name="flex min-h-[420px] min-w-0 self-stretch flex-col items-center justify-center rounded-xl border border-dashed border-[#475569] bg-[#0b1222]/40 px-4 py-8",
    )


def skeleton_lines(count: int) -> rx.Component:
    return rx.el.div(
        rx.foreach(
            rx.Var.range(count),
            lambda _: rx.el.div(
                class_name="h-4 w-full rounded-md bg-slate-700/60"
            ),
        ),
        class_name="space-y-4",
        aria_hidden=True,
    )


def loading_results() -> rx.Component:
    return rx.el.div(
        rx.el.p(
            "Reading the job description…",
            class_name="mb-6 text-sm text-slate-300",
        ),
        rx.el.span("Analyzing…", class_name="sr-only"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    class_name="size-32 shrink-0 rounded-full border-[10px] border-slate-700/60"
                ),
                rx.el.div(
                    rx.el.div(
                        class_name="h-6 w-24 rounded-full bg-slate-700/60"
                    ),
                    rx.el.div(
                        class_name="mt-3 h-4 w-20 rounded-md bg-slate-700/60"
                    ),
                    class_name="min-w-0",
                ),
                class_name="flex flex-wrap items-center gap-4 rounded-xl border border-[#334155] bg-[#0b1222]/40 p-4",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="mb-5 h-5 w-32 rounded-md bg-slate-700/60"
                ),
                skeleton_lines(3),
                class_name="rounded-xl border border-[#334155] border-l-4 p-5",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="mb-5 h-5 w-32 rounded-md bg-slate-700/60"
                ),
                skeleton_lines(2),
                class_name="rounded-xl border border-[#334155] border-l-4 p-5",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="mb-5 h-5 w-32 rounded-md bg-slate-700/60"
                ),
                rx.el.div(class_name="h-20 w-full rounded-md bg-slate-700/60"),
                class_name="rounded-xl border border-[#334155] border-l-4 p-5",
            ),
            rx.el.div(class_name="h-12 rounded-xl border border-[#334155]"),
            aria_hidden=True,
            class_name="space-y-5 motion-safe:animate-pulse",
        ),
        role="status",
        class_name="min-w-0 text-slate-300",
    )


def error_results() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "circle-alert",
                class_name="mt-0.5 size-5 shrink-0 text-red-400",
                aria_hidden=True,
            ),
            rx.el.div(
                rx.el.h3(
                    "Analysis failed", class_name="font-semibold text-slate-50"
                ),
                rx.el.p(
                    FitCheckState.error_message,
                    dir="auto",
                    class_name="mt-2 whitespace-pre-wrap break-words text-sm leading-relaxed text-red-400 [overflow-wrap:anywhere]",
                ),
                class_name="min-w-0 flex-1",
            ),
            class_name="flex items-start gap-3",
        ),
        rx.el.div(
            rx.el.button(
                "Try again",
                type="button",
                on_click=FitCheckState.analyze_fit,
                disabled=~FitCheckState.can_submit,
                class_name="min-h-11 touch-manipulation select-none rounded-lg border border-red-400/40 px-4 text-sm font-medium text-slate-50 fitcheck-press motion-safe:transition-transform duration-150 ease-[cubic-bezier(0.23,1,0.32,1)] enabled:hover:bg-white/5 enabled:active:bg-white/5 disabled:cursor-not-allowed disabled:opacity-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
            ),
            rx.el.button(
                "Dismiss",
                type="button",
                on_click=FitCheckState.dismiss_error,
                class_name="min-h-11 touch-manipulation select-none rounded-lg px-4 text-sm font-medium text-slate-300 fitcheck-press motion-safe:transition-transform duration-150 ease-[cubic-bezier(0.23,1,0.32,1)] hover:bg-white/5 active:bg-white/5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
            ),
            class_name="mt-5 flex flex-wrap gap-2",
        ),
        role="alert",
        class_name="min-w-0 rounded-xl border border-red-500/20 border-l-4 border-l-red-500 bg-red-500/10 p-5",
    )


def score_card() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            f"Fit score {FitCheckState.fit_score} out of 10, {FitCheckState.fit_label}",
            class_name="sr-only",
        ),
        rx.el.div(
            rx.el.svg(
                rx.el.circle(
                    cx="64",
                    cy="64",
                    r="52",
                    fill="none",
                    stroke="#334155",
                    stroke_width="8",
                ),
                rx.el.circle(
                    cx="64",
                    cy="64",
                    r="52",
                    fill="none",
                    stroke_width="8",
                    stroke=rx.match(
                        FitCheckState.fit_label,
                        ("Strong fit", "#22c55e"),
                        ("Moderate fit", "#f59e0b"),
                        "#ef4444",
                    ),
                    custom_attrs={
                        "strokeDasharray": FitCheckState.score_dasharray,
                        "strokeLinecap": "round",
                        "transform": "rotate(-90 64 64)",
                    },
                ),
                view_box="0 0 128 128",
                aria_hidden=True,
                class_name="absolute inset-0 size-full",
            ),
            rx.el.div(
                rx.el.span(
                    FitCheckState.fit_score,
                    class_name="text-[56px] font-bold leading-none tracking-tight text-slate-50 tabular-nums",
                ),
                rx.el.span("/10", class_name="mt-1 text-sm text-slate-400"),
                class_name="relative flex size-full flex-col items-center justify-center",
            ),
            aria_hidden=True,
            class_name="relative size-32 shrink-0",
        ),
        rx.el.div(
            rx.el.span(
                FitCheckState.fit_label,
                class_name=rx.match(
                    FitCheckState.fit_label,
                    (
                        "Strong fit",
                        "inline-block w-fit rounded-full bg-green-500/15 px-3 py-1.5 text-xs font-semibold text-green-400",
                    ),
                    (
                        "Moderate fit",
                        "inline-block w-fit rounded-full bg-amber-500/15 px-3 py-1.5 text-xs font-semibold text-amber-400",
                    ),
                    "inline-block w-fit rounded-full bg-red-500/15 px-3 py-1.5 text-xs font-semibold text-red-400",
                ),
            ),
            rx.el.p(
                "Fit score",
                class_name="mt-3 text-sm font-medium text-slate-300",
            ),
            class_name="min-w-0",
        ),
        class_name="flex min-w-0 flex-wrap items-center justify-center gap-4 rounded-xl border border-[#334155] bg-[#0b1222]/40 p-4 sm:justify-start",
    )


def analysis_results() -> rx.Component:
    return rx.el.div(
        score_card(),
        rx.el.section(
            rx.el.h3(
                "Your Strengths",
                class_name="mb-4 text-base font-semibold text-slate-50",
            ),
            rx.cond(
                FitCheckState.strengths.length() > 0,
                rx.el.ul(
                    rx.foreach(FitCheckState.strengths, strengths_item),
                    class_name="space-y-3",
                ),
                rx.el.p(
                    "No strengths were returned by the analysis.",
                    class_name="text-sm leading-relaxed text-slate-400",
                ),
            ),
            class_name="min-w-0 rounded-xl border border-[#334155] border-l-4 border-l-green-500 bg-[#0b1222]/25 p-5",
        ),
        rx.el.section(
            rx.el.h3(
                "Gaps to Address",
                class_name="mb-4 text-base font-semibold text-slate-50",
            ),
            rx.cond(
                FitCheckState.gaps.length() > 0,
                rx.el.ul(
                    rx.foreach(FitCheckState.gaps, gaps_item),
                    class_name="space-y-3",
                ),
                rx.el.p(
                    "No gaps were returned by the analysis.",
                    class_name="text-sm leading-relaxed text-slate-400",
                ),
            ),
            class_name="min-w-0 rounded-xl border border-[#334155] border-l-4 border-l-amber-500 bg-[#0b1222]/25 p-5",
        ),
        rx.el.section(
            rx.el.h3(
                rx.icon(
                    "quote",
                    class_name="size-4 shrink-0 text-slate-300",
                    aria_hidden=True,
                ),
                "Recommendation",
                class_name="mb-3 flex items-center gap-2 text-base font-semibold text-slate-50",
            ),
            rx.el.p(
                rx.cond(
                    FitCheckState.recommendation.strip() != "",
                    FitCheckState.recommendation,
                    "No recommendation was returned by the analysis.",
                ),
                dir="auto",
                class_name="whitespace-pre-wrap break-words text-sm leading-relaxed text-slate-300 [overflow-wrap:anywhere]",
            ),
            class_name="min-w-0 rounded-xl border border-[#3b82f6]/20 border-l-4 border-l-[#3b82f6] bg-[#3b82f6]/10 p-5",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon(
                    "rotate-ccw", class_name="size-4 shrink-0", aria_hidden=True
                ),
                "Analyze Another Role",
                type="button",
                on_click=FitCheckState.reset_analysis,
                class_name="flex min-h-12 w-full touch-manipulation select-none items-center justify-center gap-2 rounded-xl border border-[#334155] bg-transparent px-3 py-3 text-sm font-semibold text-slate-200 fitcheck-press motion-safe:transition-transform duration-150 ease-[cubic-bezier(0.23,1,0.32,1)] hover:bg-white/5 active:bg-white/5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
            ),
            rx.el.p(
                "Clears both inputs and these results.",
                class_name="mt-3 text-center text-xs leading-relaxed text-slate-400",
            ),
        ),
        class_name="min-w-0 space-y-5 motion-safe:transition-opacity motion-safe:duration-200 motion-safe:ease-[cubic-bezier(0.23,1,0.32,1)] motion-safe:starting:opacity-0",
    )


def results_panel() -> rx.Component:
    return rx.el.section(
        rx.el.h2(
            "Your analysis",
            id="results-title",
            class_name="mb-6 text-xl font-semibold tracking-tight text-slate-50",
        ),
        rx.el.div(
            rx.match(
                rx.cond(
                    FitCheckState.is_loading,
                    "loading",
                    rx.cond(
                        FitCheckState.error_message != "",
                        "error",
                        rx.cond(FitCheckState.show_results, "results", "empty"),
                    ),
                ),
                ("loading", loading_results()),
                ("error", error_results()),
                ("results", analysis_results()),
                empty_results(),
            ),
            aria_live="polite",
            aria_busy=FitCheckState.is_loading,
            class_name="grid min-h-[420px] min-w-0 items-start lg:min-h-[54rem]",
        ),
        id="results-panel",
        aria_labelledby="results-title",
        class_name="min-w-0 scroll-mt-8 self-start rounded-2xl border border-[#334155] bg-[#1e293b]/80 p-4 text-slate-300 shadow-sm sm:p-6 md:p-8 lg:sticky lg:top-8",
    )
    
