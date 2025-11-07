import reflex as rx
from app.state import AuraState
from app.hologram_component import robot_avatar


def audio_player() -> rx.Component:
    """An invisible audio player that plays when a source is available."""
    return rx.el.audio(
        id="tts-audio",
        src=AuraState.audio_source,
        custom_attrs={"autoPlay": True, "controls": False},
        class_name="hidden",
    )


def status_panel() -> rx.Component:
    """The side panel displaying status updates."""
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "SYSTEM STATUS",
                    class_name="font-mono text-sm text-cyan-300 tracking-widest",
                ),
                rx.el.div(
                    class_name=AuraState.robot_glow_class
                    + " w-3 h-3 rounded-full animate-pulse"
                ),
                class_name="flex items-center justify-between p-4 border-b border-cyan-300/20",
            ),
            rx.el.div(
                rx.foreach(
                    AuraState.status_history,
                    lambda line: rx.el.p(
                        f"> {line}", class_name="font-mono text-xs text-green-300/70"
                    ),
                ),
                class_name="flex-grow p-4 overflow-y-auto flex flex-col-reverse gap-2",
            ),
        ),
        class_name="hidden lg:flex w-72 h-full flex-col bg-black/30 border-l border-cyan-500/20 backdrop-blur-sm",
    )


def control_panel() -> rx.Component:
    """The bottom panel with input controls."""
    return rx.el.div(
        rx.el.div(
            rx.el.button(
                rx.icon("mic", class_name="w-6 h-6"),
                on_click=AuraState.on_mic_click,
                class_name="p-4 bg-cyan-400/20 text-cyan-300 rounded-full transition-all duration-300 hover:bg-cyan-400/40 hover:shadow-[0_0_20px_theme(colors.cyan.400)] active:scale-95",
            ),
            rx.el.form(
                rx.el.input(
                    name="user_input",
                    placeholder="Type your command...",
                    class_name="flex-grow bg-transparent border-b-2 border-cyan-300/30 focus:border-cyan-300 focus:ring-0 placeholder-cyan-200/40 font-mono text-cyan-200",
                    default_value=AuraState.user_input,
                ),
                rx.el.button(
                    "SEND",
                    type="submit",
                    class_name="px-6 py-2 border-2 border-cyan-300/50 text-cyan-300 font-mono tracking-widest rounded-lg transition-all duration-300 hover:bg-cyan-300/20 hover:shadow-[0_0_15px_theme(colors.cyan.300)] active:scale-95",
                ),
                on_submit=AuraState.handle_submit,
                reset_on_submit=True,
                class_name="flex items-center gap-4 w-full max-w-xl",
            ),
        ),
        class_name="absolute bottom-0 left-0 right-0 p-6 flex justify-center items-center bg-gradient-to-t from-gray-900 via-gray-900/80 to-transparent",
    )


def index() -> rx.Component:
    return rx.el.main(
        robot_avatar(),
        audio_player(),
        control_panel(),
        status_panel(),
        class_name="font-['Inter'] circuit-bg w-screen h-screen overflow-hidden flex text-white relative",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=["/animations.css"],
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Roboto+Mono&display=swap",
            rel="stylesheet",
        ),
        rx.el.script(src="/js/speech.js"),
    ],
)
app.add_page(index)