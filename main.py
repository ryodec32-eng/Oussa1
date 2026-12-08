from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class WadiAlMaarifaLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=24, spacing=16, **kwargs)
        self.status_label = Label(
            text="Wadi Al-Maarifa\nEducational App",
            halign="center",
            valign="middle",
            font_size="24sp",
        )
        self.action_button = Button(
            text="Start Learning",
            size_hint=(1, 0.25),
            font_size="20sp",
        )
        self.action_button.bind(on_press=self.on_start_press)
        self.add_widget(self.status_label)
        self.add_widget(self.action_button)

    def on_start_press(self, instance):
        self.status_label.text = "Welcome to Wadi Al-Maarifa!\nReady for lessons."


class WadiAlMaarifaApp(App):
    def build(self):
        self.title = "Wadi Al-Maarifa"
        return WadiAlMaarifaLayout()


if __name__ == "__main__":
    WadiAlMaarifaApp().run()
