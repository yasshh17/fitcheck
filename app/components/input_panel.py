import reflex as rx
from app.states.fitcheck_state import FitCheckState


def input_field(
    label: str,
    field_id: str,
    step: str,
    placeholder: str,
    value: rx.Var[str],
    count: rx.Var[str],
    on_change: rx.event.EventType,
    on_clear: rx.event.EventType,
    clear_label: str,
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            rx.el.span(
                step,
                class_name="flex size-6 shrink-0 items-center justify-center rounded-md bg-[#3b82f6]/15 text-xs font-semibold text-blue-400",
                aria_hidden=True,
            ),
            rx.el.span(label, class_name="min-w-0 break-words"),
            html_for=field_id,
            class_name="mb-3 flex items-center gap-2.5 text-sm font-semibold text-slate-200",
        ),
        rx.el.textarea(
            id=field_id,
            default_value=value,
            placeholder=placeholder,
            on_change=on_change,
            on_key_down=FitCheckState.handle_key_down,
            rows=10,
            max_length=15000,
            dir="auto",
            aria_describedby=f"{field_id}-helper",
            class_name="block min-h-56 w-full min-w-0 overscroll-contain resize-y rounded-xl border border-[#334155] bg-[#0b1222] p-4 text-base leading-relaxed text-slate-200 placeholder:text-slate-400 [overflow-wrap:anywhere] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
        ),
        rx.el.div(
            rx.el.span(
                count,
                class_name="min-w-0 text-xs tabular-nums text-slate-400 [overflow-wrap:anywhere]",
            ),
            rx.el.div(
                rx.el.span(
                    rx.icon(
                        "check",
                        class_name="size-3.5 shrink-0",
                        aria_hidden=True,
                    ),
                    "Added",
                    class_name="flex items-center gap-1 text-xs text-green-400",
                ),
                rx.el.button(
                    "Clear",
                    type="button",
                    on_click=on_clear,
                    aria_label=clear_label,
                    class_name="min-h-11 min-w-11 touch-manipulation select-none rounded-md px-2 text-xs font-medium text-slate-300 fitcheck-press motion-safe:transition-transform duration-150 ease-[cubic-bezier(0.23,1,0.32,1)] hover:bg-white/5 hover:text-slate-50 active:bg-white/5 active:text-slate-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
                ),
                aria_hidden=value.strip() == "",
                class_name=rx.cond(
                    value.strip() != "",
                    "flex shrink-0 items-center gap-1",
                    "invisible pointer-events-none flex shrink-0 items-center gap-1",
                ),
            ),
            id=f"{field_id}-helper",
            class_name="mt-1 grid min-h-11 grid-cols-[minmax(0,1fr)_auto] items-center gap-x-2 text-slate-400",
        ),
        class_name="min-w-0",
    )


def input_panel() -> rx.Component:
    return rx.el.section(
        rx.el.h2(
            "Your inputs",
            id="inputs-title",
            class_name="text-xl font-semibold tracking-tight text-slate-50",
        ),
        rx.el.p(
            "Start with the role, then add your experience.",
            class_name="mt-2 mb-7 text-sm leading-relaxed text-slate-400",
        ),
        rx.el.div(
            input_field(
                "Job Description",
                "job-description",
                "1",
                "Paste the full job description here...",
                FitCheckState.job_description,
                FitCheckState.job_char_label,
                FitCheckState.set_job_description,
                FitCheckState.clear_job_description,
                "Clear job description",
            ),
            input_field(
                "Resume / Candidate Background",
                "resume-text",
                "2",
                "Paste your resume or background summary here...",
                FitCheckState.resume_text,
                FitCheckState.resume_char_label,
                FitCheckState.set_resume_text,
                FitCheckState.clear_resume_text,
                "Clear resume text",
            ),
            class_name="space-y-5",
        ),
        rx.el.button(
            rx.cond(
                FitCheckState.is_loading,
                rx.icon(
                    "loader-circle",
                    class_name="size-5 shrink-0 motion-safe:animate-spin",
                    aria_hidden=True,
                ),
                rx.icon(
                    "sparkles", class_name="size-5 shrink-0", aria_hidden=True
                ),
            ),
            rx.el.span(
                rx.el.span(
                    "Analyze Fit",
                    aria_hidden=FitCheckState.is_loading,
                    class_name=rx.cond(
                        FitCheckState.is_loading,
                        "invisible col-start-1 row-start-1",
                        "col-start-1 row-start-1",
                    ),
                ),
                rx.el.span(
                    "Analyzing fit…",
                    aria_hidden=~FitCheckState.is_loading,
                    class_name=rx.cond(
                        FitCheckState.is_loading,
                        "col-start-1 row-start-1",
                        "invisible col-start-1 row-start-1",
                    ),
                ),
                class_name="grid place-items-center",
            ),
            type="button",
            on_click=FitCheckState.analyze_fit,
            disabled=~FitCheckState.can_submit,
            aria_busy=FitCheckState.is_loading,
            class_name="mt-6 flex h-12 min-h-12 w-full touch-manipulation select-none items-center justify-center gap-2 rounded-xl bg-[#3b82f6] px-3 text-sm font-semibold text-white fitcheck-press motion-safe:transition-transform duration-150 ease-[cubic-bezier(0.23,1,0.32,1)] enabled:hover:bg-[#2563eb] enabled:active:bg-[#2563eb] disabled:cursor-not-allowed disabled:opacity-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3b82f6] focus-visible:ring-offset-2 focus-visible:ring-offset-[#0f172a]",
        ),
        rx.el.p(
            rx.el.span(
                "Tip: press Ctrl/⌘ + Enter to analyze.",
                aria_hidden=(FitCheckState.job_description.strip() == "")
                | (FitCheckState.resume_text.strip() == ""),
                class_name=rx.cond(
                    (FitCheckState.job_description.strip() != "")
                    & (FitCheckState.resume_text.strip() != ""),
                    "col-start-1 row-start-1",
                    "invisible col-start-1 row-start-1",
                ),
            ),
            rx.el.span(
                "Add both a job description and a resume to continue.",
                aria_hidden=(FitCheckState.job_description.strip() != "")
                & (FitCheckState.resume_text.strip() != ""),
                class_name=rx.cond(
                    (FitCheckState.job_description.strip() != "")
                    & (FitCheckState.resume_text.strip() != ""),
                    "invisible col-start-1 row-start-1",
                    "col-start-1 row-start-1",
                ),
            ),
            class_name="mt-3 grid min-h-10 items-start text-center text-xs leading-relaxed text-slate-400",
        ),
        aria_labelledby="inputs-title",
        class_name="min-w-0 rounded-2xl border border-[#334155] bg-[#1e293b]/80 p-4 text-slate-300 shadow-sm sm:p-6 md:p-8",
    )
    
