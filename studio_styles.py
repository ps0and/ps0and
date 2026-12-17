STUDIO_CSS = """
<style>
[data-testid="stMainBlockContainer"] {
    width: 100%;
    max-width: 72rem;
    padding: 4rem clamp(1rem, 3vw, 2rem) 2rem;
    margin-inline: auto;
}
[data-testid="stExpandSidebarButton"] {
    width: auto;
    padding-inline: 0.5rem;
    gap: 0.375rem;
    color: #2f2d2b;
}
[data-testid="stExpandSidebarButton"]::after {
    content: "MAIN 열기";
    font-size: 0.875rem;
    font-weight: 700;
    white-space: nowrap;
}
.st-key-lesson_overview {
    gap: 0;
    border: 1px solid #dcd8d4;
    border-radius: 0.875rem;
    overflow: hidden;
    background: #fff;
    box-shadow: 0 0.25rem 0.75rem rgba(47, 45, 43, 0.04);
}
.st-key-lesson_actions {
    padding: 0.5rem clamp(0.875rem, 2vw, 1.5rem);
    border-bottom: 1px solid #e6e2de;
    background: #f7f6f5;
    color: #5d5651;
}
.st-key-lesson_fold button {
    width: 2.75rem;
    min-height: 2.75rem;
    padding: 0;
}
.st-key-lesson_fold button p {
    font-size: 1.35rem;
    font-weight: 700;
    transform: scaleX(1.35);
}
.st-key-lesson_fold_down button p {
    transform: scaleX(1.35) rotate(90deg);
}
.lesson-overview__number {
    padding: 0.1875rem 0.625rem;
    border: 1px solid #ecd4d7;
    border-radius: 0.375rem;
    background: #fff;
    color: #9e2636;
    white-space: nowrap;
}
.st-key-lesson_action_buttons [data-testid="stButton"] button {
    width: 4.625rem;
    min-height: 2.375rem;
    justify-content: center;
}
@media (max-width: 420px) {
    .st-key-lesson_action_buttons [data-testid="stButton"] button {
        width: 3.75rem;
        padding-inline: 0.25rem;
    }
}
.st-key-login_fields [data-testid="stTextInput"] {
    min-width: 0;
}
.st-key-lesson_overview .st-key-lesson_input {
    --panel-inset: clamp(0.875rem, 2vw, 1.5rem);
    box-sizing: border-box;
    width: calc(100% - var(--panel-inset) - var(--panel-inset));
    max-width: calc(100% - var(--panel-inset) - var(--panel-inset));
    margin: var(--panel-inset);
    border-color: #e6e2de;
    background: #fff;
}
.st-key-lesson_input [data-testid="stForm"] {
    border: 0;
    padding: 0;
}
.st-key-lesson_overview .st-key-lesson_reveal {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    grid-template-rows: 0fr;
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: grid-template-rows 240ms ease, opacity 160ms ease, visibility 0s linear 240ms;
}
.st-key-lesson_overview .st-key-lesson_reveal > * {
    width: 100%;
    min-width: 0;
    min-height: 0;
    overflow: hidden;
}
.st-key-lesson_overview:has(.st-key-lesson_fold_down) .st-key-lesson_reveal {
    grid-template-rows: 1fr;
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
    transition-delay: 0s;
}
@media (prefers-reduced-motion: reduce) {
    .st-key-lesson_overview .st-key-lesson_reveal {
        transition: none;
    }
}
.lesson-overview__body {
    padding: clamp(0.875rem, 2vw, 1.5rem);
}
.lesson-overview__body h2 {
    margin: 0 0 0.375rem;
    padding: 0;
    font-size: clamp(1.25rem, 2.5vw, 1.65rem);
    line-height: 1.3;
}
.lesson-overview__body p {
    margin: 0;
    color: #5d5651;
}
.lesson-overview__details {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 10rem), 1fr));
    gap: 0.625rem;
    margin: 1rem 0 0;
}
.lesson-overview__details > div {
    padding: 0.625rem 0.875rem;
    border: 1px solid #e6e2de;
    border-radius: 0.5rem;
}
.lesson-overview__details dt {
    color: #5d5651;
    font-size: 0.875rem;
}
.lesson-overview__details dd {
    margin: 0.1875rem 0 0;
    font-size: 1.0625rem;
    font-weight: 700;
}
.st-key-activity_stages [role="tablist"] {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    column-gap: 0.5rem;
    row-gap: 1rem;
    padding: 0.25rem 0 0.875rem;
    border-bottom: 0;
}
.st-key-activity_stages [role="tablist"]::after {
    content: none;
}
.st-key-activity_stages [role="tab"] {
    justify-content: center;
    min-width: 0;
    min-height: 2.875rem;
    padding: 0.375rem 0.5rem;
    border: 1px solid #e2bdc2;
    border-radius: 0.625rem;
    background: #fbf1f2;
    color: #2f2d2b;
}
.st-key-activity_stages [role="tab"] p {
    font-size: 1rem;
    font-weight: 700;
}
.st-key-activity_stages [role="tab"]:hover {
    border-color: #c53948;
}
.st-key-activity_stages [role="tab"][aria-selected="true"] {
    border-color: #c53948;
    background: #c53948;
    color: white;
}
.st-key-activity_stages [role="tab"][aria-selected="true"]::after {
    content: "";
    position: absolute;
    inset-inline: 12%;
    bottom: -0.625rem;
    height: 0.3125rem;
    border-radius: 999px;
    background: #c53948;
    pointer-events: none;
}
.st-key-activity_stages [role="tabpanel"] {
    margin-top: 0.625rem;
    padding: clamp(0.75rem, 2vw, 1.5rem);
    border: 1px solid #dcd8d4;
    border-radius: 0.875rem;
    background: #ffffff;
}
.st-key-activity_stages [role="tab"]:focus-visible {
    outline: 2px solid #c53948;
    outline-offset: 2px;
}
.st-key-activity_stages .react-aria-SelectionIndicator,
.st-key-activity_stages [data-baseweb="tab-highlight"] {
    display: none;
}
@media (max-width: 560px) {
    .st-key-studio_title h1 {
        font-size: clamp(1.375rem, 7vw, 1.75rem);
    }
    .st-key-activity_stages [role="tablist"] {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
</style>
"""
