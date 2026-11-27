from . import theme


class TeacherProfilesScreen:
    """
    Teacher Profiles placeholder, opened from the Home Screen's
    "Login" button. Intentionally empty for now: no forms, no
    storage, no authentication -- those will be added later.

    Same contract as HelpScreen / SettingsScreen: takes a parent
    frame, builds into it, and calls `on_back()` for navigation
    (App decides what to show).
    """

    def __init__(self, parent, on_back):

        self.container = theme.page(parent)

        theme.screen_header(
            self.container,
            "Teacher Profiles",
            on_back=on_back
        )

        card = theme.card(self.container)

        card.pack(
            fill="both",
            expand=True
        )

        theme.label(
            card,
            "Coming Soon",
            size=22,
            weight="bold",
            color=theme.ACCENT
        ).pack(expand=True)
