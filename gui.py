import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import pyperclip

from password_generator import PasswordGenerator
from password_manager import PasswordManager

# ==============================
# CONFIGURATION
# ==============================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ==============================
# MAIN APPLICATION
# ==============================

class PasswordGUI(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.generator = PasswordGenerator()
        self.manager = PasswordManager()
        self.passwords = []
        self.title(
            "🔐 Smart Password Generator Pro | Cyber Edition"
        )

        self.geometry(
            "1000x1000"
        )
        self.minsize(1000,900)
        self.state("zoomed")

        self.configure(
            fg_color="#050816"
        )


        self.passwords = []

        self.show_password = False


        self.create_ui()
        self.create_buttons()


    # ==============================
    # CREATE USER INTERFACE
    # ==============================

    def create_ui(self):


        # ==========================
        # HEADER
        # ==========================

        from PIL import Image
        import customtkinter as ctk

        # Header Frame
        header = ctk.CTkFrame(
            self,
            fg_color="#0B1220",
            corner_radius=20
        )
        header.pack(fill="x", padx=20, pady=20)

        # Load Logo
        try:
            logo = Image.open("assets/logo.png")

            self.logo_image = ctk.CTkImage(
                light_image=logo,
                dark_image=logo,
                size=(80, 80)
            )

            logo_label = ctk.CTkLabel(
                header,
                image=self.logo_image,
                text=""
            )

            logo_label.pack(side="left", padx=20)

        except FileNotFoundError:
            print("assets/logo.png not found")



        title = ctk.CTkLabel(

            header,

            text=
            "SMART PASSWORD GENERATOR PRO\n"
            "CYBER SECURITY EDITION",

            font=
            (
                "Arial",
                28,
                "bold"
            ),

            text_color="#00FF99"

        )


        title.pack(side="left", padx=10)



        # ==========================
        # SETTINGS SECTION
        # ==========================


        settings = ctk.CTkFrame(

            self,

            fg_color="#0B1220",

            corner_radius=20

        )


        settings.pack(fill="x", padx=20, pady=5)



        # Password Length


        ctk.CTkLabel(

            settings,

            text="🔢 Password Length",

            font=
            (
                "Arial",
                18,
                "bold"
            )

        ).pack(

            anchor="w",

            padx=20,

            pady=10

        )


        self.length_slider = ctk.CTkSlider(

            settings,

            from_=4,

            to=60,

            number_of_steps=60,

            command=self.update_length,

            progress_color="#00FF99"

        )


        self.length_slider.set(
            15
        )


        self.length_slider.pack(
            fill="x",
            padx=80,
            pady=5
        )



        self.length_label = ctk.CTkLabel(

            settings,

            text="16 Characters",

            font=
            (
                "Arial",
                14
            )

        )


        self.length_label.pack(

            pady=10

        )



        # ==========================
        # CHARACTER OPTIONS
        # ==========================


        option_frame = ctk.CTkFrame(

            settings,

            fg_color="transparent"

        )


        option_frame.pack(

            pady=10

        )


        self.upper_var = ctk.BooleanVar(
            value=True
        )

        self.lower_var = ctk.BooleanVar(
            value=True
        )

        self.number_var = ctk.BooleanVar(
            value=True
        )

        self.symbol_var = ctk.BooleanVar(
            value=True
        )



        ctk.CTkCheckBox(

            option_frame,

            text="Uppercase",

            variable=self.upper_var

        ).grid(

            row=0,

            column=0,

            padx=40,

            pady=10

        )



        ctk.CTkCheckBox(

            option_frame,

            text="Lowercase",

            variable=self.lower_var

        ).grid(

            row=0,

            column=1,

            padx=40

        )



        ctk.CTkCheckBox(

            option_frame,

            text="Numbers",

            variable=self.number_var

        ).grid(

            row=1,

            column=0,

            padx=40,

            pady=10

        )



        ctk.CTkCheckBox(

            option_frame,

            text="Symbols",

            variable=self.symbol_var

        ).grid(

            row=1,

            column=1,

            padx=40

        )



        # ==========================
        # PASSWORD COUNT
        # ==========================


        count_frame = ctk.CTkFrame(

            settings,

            fg_color="transparent"

        )


        count_frame.pack(

            pady=10

        )


        ctk.CTkLabel(

            count_frame,

            text="Number of Passwords:",

            font=
            (
                "Arial",
                16
            )

        ).pack(

            side="left",

            padx=10

        )


        self.count_entry = ctk.CTkEntry(

            count_frame,

            width=120

        )


        self.count_entry.insert(

            0,

            "5"

        )


        self.count_entry.pack(

            side="left"

        )



        # ==========================
        # PASSWORD OUTPUT
        # ==========================


        output = ctk.CTkFrame(

            self,

            fg_color="#0B1220",

            corner_radius=20

        )


        output.pack(fill="both", expand=True, padx=20, pady=5)


        ctk.CTkLabel(

            output,

            text="🔑 Generated Passwords",

            font=
            (
                "Arial",
                20,
                "bold"
            ),

            text_color="#00FF99"

        ).pack(

            pady=10

        )


        self.password_box = ctk.CTkTextbox(
            output,
            height=120,
            width=850,
            font=("Consolas", 15)
        )

        


        self.password_box.pack(

            padx=10,

            pady=5

        )



        # ==========================
        # SECURITY ANALYSIS
        # ==========================


        analysis = ctk.CTkFrame(

            self,

            fg_color="#0B1220",

            corner_radius=20

        )


        analysis.pack(

            fill="x",

            padx=20,

            pady=10

        )


        self.strength_label = ctk.CTkLabel(

            analysis,

            text="Security Level : ---",

            font=
            (
                "Arial",
                18,
                "bold"
            )

        )


        self.strength_label.pack(
            pady=5
        )


        self.entropy_label = ctk.CTkLabel(

            analysis,

            text="Entropy : ---",

            font=
            (
                "Arial",
                16
            )

        )


        self.entropy_label.pack()



        self.progress = ctk.CTkProgressBar(

            analysis,

            width=500,

            progress_color="#00FF99"

        )


        self.progress.set(
            0
        )


        self.progress.pack(

            pady=10

        )

        # ==============================
    # BUTTON PANEL
    # ==============================

    def create_buttons(self):
        print("BUTTONS CREATED")
        button_frame = ctk.CTkFrame(
            self,
            fg_color="#101A2E",
            corner_radius=25,
            height=80
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )


        ctk.CTkButton(
            button_frame,
            text="⚡ Generate Password",
            command=self.generate_passwords,
            width=240,
            height=50,
            font=("Arial", 18, "bold"),
            fg_color="#00C853",
            hover_color="#00E676"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )


        ctk.CTkButton(
            button_frame,
            text="📋 Copy",
            command=self.copy_password,
            width=110,
            height=40,
            font=("Arial", 14)
        ).grid(
            row=0,
            column=1,
            padx=10
        )


        ctk.CTkButton(
            button_frame,
            text="👁 Show / Hide",
            command=self.toggle_password_visibility,
            height=40,
            width=110,
            font=("Arial", 14)
        ).grid(
            row=0,
            column=2,
            padx=10
        )


        ctk.CTkButton(
            button_frame,
            text="💾 Save",
            command=self.save_passwords,
            width=110,
            height=40,
            font=("Arial", 14)
        ).grid(
            row=0,
            column=3,
            padx=10
        )


        ctk.CTkButton(
            button_frame,
            text="🗑 Clear",
            command=self.clear_output,
            width=110,
            height=40,
            font=("Arial", 14)
        ).grid(
            row=0,
            column=4,
            padx=10
        )


    # ==============================
    # UPDATE LENGTH
    # ==============================

    def update_length(self, value):

        self.length_label.configure(
            text=f"{int(value)} Characters"
        )


    # ==============================
    # GENERATE PASSWORDS
    # ==============================

    def generate_passwords(self):

        try:

            self.password_box.delete(
                "1.0",
                "end"
            )

            self.passwords.clear()


            length = int(
                self.length_slider.get()
            )


            count = int(
                self.count_entry.get()
            )


            charset = self.generator.charset_size(
                self.upper_var.get(),
                self.lower_var.get(),
                self.number_var.get(),
                self.symbol_var.get()
            )


            if charset == 0:

                messagebox.showwarning(
                    "Warning",
                    "Select at least one character type"
                )

                return



            last_entropy = 0


            for i in range(count):

                password = self.generator.generate_password(
                    length,
                    self.upper_var.get(),
                    self.lower_var.get(),
                    self.number_var.get(),
                    self.symbol_var.get()
                )


                self.passwords.append(password)


                if self.show_password:

                    display = password

                else:

                    display = "*" * len(password)


                self.password_box.insert(
                    "end",
                    f"{i+1}. {display}\n\n"
                )


                last_entropy = self.generator.calculate_entropy(
                    length,
                    charset
                )


            self.update_security(
                last_entropy
            )


        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    # ==============================
    # SECURITY METER
    # ==============================

    def update_security(self, entropy):


        if entropy < 40:

            level = "Weak 🔴"
            progress = 0.2
            color = "#FF4444"


        elif entropy < 60:

            level = "Fair 🟠"
            progress = 0.4
            color = "#FF9900"


        elif entropy < 80:

            level = "Good 🟡"
            progress = 0.6
            color = "#FFFF00"


        elif entropy < 100:

            level = "Strong 🟢"
            progress = 0.8
            color = "#00FF99"


        else:

            level = "Military Grade 🟣"
            progress = 1.0
            color = "#AA66FF"



        self.strength_label.configure(
            text=f"Security Level : {level}",
            text_color=color
        )


        self.entropy_label.configure(
            text=f"Entropy : {entropy} bits"
        )


        self.progress.configure(
            progress_color=color
        )


        self.progress.set(
            progress
        )


    # ==============================
    # COPY PASSWORD
    # ==============================

    def copy_password(self):

        if not self.passwords:

            messagebox.showwarning(
                "Warning",
                "Generate password first"
            )

            return


        pyperclip.copy(
            self.passwords[-1]
        )


        messagebox.showinfo(
            "Copied",
            "Password copied successfully 🔐"
        )



    # ==============================
    # SHOW / HIDE
    # ==============================

    def toggle_password_visibility(self):

        self.show_password = not self.show_password


        self.password_box.delete(
            "1.0",
            "end"
        )


        for i, password in enumerate(
            self.passwords,
            start=1
        ):


            if self.show_password:

                display = password

            else:

                display = "*" * len(password)


            self.password_box.insert(
                "end",
                f"{i}. {display}\n\n"
            )



    # ==============================
    # SAVE PASSWORDS
    # ==============================

    def save_passwords(self):

        if not self.passwords:

            messagebox.showwarning(
                "Warning",
                "Nothing to save"
            )

            return


        for password in self.passwords:
            self.manager.save_password(
                password
            )


        messagebox.showinfo(
            "Saved",
            "Passwords saved successfully 💾"
        )



    # ==============================
    # CLEAR
    # ==============================

    def clear_output(self):

        self.password_box.delete(
            "1.0",
            "end"
        )


        self.passwords.clear()


        self.progress.set(
            0
        )


        self.strength_label.configure(
            text="Security Level : ---",
            text_color="white"
        )


        self.entropy_label.configure(
            text="Entropy : ---"
        )



# ==============================
# START APPLICATION
# ==============================

if __name__ == "__main__":

    app = PasswordGUI()

    app.mainloop()
