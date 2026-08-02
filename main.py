from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup


class LoginScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=10, **kwargs)

        self.add_widget(Label(text="Notes App", font_size=30))

        self.username = TextInput(
            hint_text="Username",
            multiline=False
        )
        self.add_widget(self.username)

        self.password = TextInput(
            hint_text="Password",
            password=True,
            multiline=False
        )
        self.add_widget(self.password)

        login_btn = Button(
            text="Login",
            size_hint=(1, 0.2)
        )
        login_btn.bind(on_press=self.login)
        self.add_widget(login_btn)

        signup_btn = Button(
            text="Sign Up",
            size_hint=(1, 0.2)
        )
        signup_btn.bind(on_press=self.signup)
        self.add_widget(signup_btn)

    def login(self, instance):
        if self.username.text == "admin" and self.password.text == "1234":

            self.clear_widgets()

            self.add_widget(Label(text="My Notes", font_size=30))

            self.note = TextInput(
                hint_text="Write your note here..."
            )
            self.add_widget(self.note)

            save_btn = Button(text="Save Note")
            save_btn.bind(on_press=self.save_note)
            self.add_widget(save_btn)

        else:
            Popup(
                title="Login Failed",
                content=Label(text="Wrong Username or Password"),
                size_hint=(0.7, 0.4)
            ).open()

    def signup(self, instance):
        if self.username.text == "" or self.password.text == "":
            Popup(
                title="Error",
                content=Label(text="Enter Username & Password"),
                size_hint=(0.7, 0.4)
            ).open()
            return

        with open("users.txt", "a") as file:
            file.write(f"{self.username.text}:{self.password.text}\n")

        Popup(
            title="Success",
            content=Label(text="Account Created!"),
            size_hint=(0.7, 0.4)
        ).open()

    def save_note(self, instance):
        with open("notes.txt", "w") as file:
            file.write(self.note.text)

        Popup(
            title="Success",
            content=Label(text="Note Saved!"),
            size_hint=(0.7, 0.4)
        ).open()


class NotesApp(App):
    def build(self):
        return LoginScreen()


NotesApp().run()
