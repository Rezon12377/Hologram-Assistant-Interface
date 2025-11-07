import reflex as rx
from app.state import AuraState


def robot_avatar() -> rx.Component:
    """The central CSS-based 3D hologram component for AURA."""
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(class_name="robot-face-plate"),
                rx.el.div(class_name="robot-eye left"),
                rx.el.div(class_name="robot-eye right"),
                class_name="robot-head",
            ),
            rx.el.div(class_name="robot-neck"),
            rx.el.div(
                rx.el.div(class_name="robot-chest-main"),
                rx.el.div(class_name="robot-chest-plate-top"),
                rx.el.div(class_name="robot-chest-plate-bottom"),
                rx.el.div(
                    rx.el.div(class_name="robot-core-glow-outer"),
                    rx.el.div(class_name="robot-core-glow-inner"),
                    class_name="robot-core",
                ),
                class_name="robot-torso",
            ),
            rx.el.div(
                rx.el.div(class_name="robot-shoulder"),
                rx.el.div(class_name="robot-upper-arm"),
                rx.el.div(class_name="robot-elbow"),
                rx.el.div(class_name="robot-forearm"),
                rx.el.div(class_name="robot-hand"),
                class_name="robot-arm left",
            ),
            rx.el.div(
                rx.el.div(class_name="robot-shoulder"),
                rx.el.div(class_name="robot-upper-arm"),
                rx.el.div(class_name="robot-elbow"),
                rx.el.div(class_name="robot-forearm"),
                rx.el.div(class_name="robot-hand"),
                class_name="robot-arm right",
            ),
            rx.el.div(
                *[rx.el.div(class_name=f"ray ray-{i + 1}") for i in range(8)],
                class_name="light-rays",
            ),
            id="robot-body",
            class_name=f"robot-container {AuraState.robot_animation_class}",
        ),
        rx.el.div(
            class_name="absolute bottom-0 h-1/4 w-full bg-gradient-to-t from-cyan-400/20 to-transparent blur-3xl"
        ),
        class_name="relative flex items-center justify-center w-full h-full pt-20",
    )