from tkinter import *
from tkinter import messagebox
import re
import json
from pathlib import Path

class Theme:
    GREEN = "#2E7D32"
    DARK_GREEN = "#14532D"
    LIGHT_GREEN = "#EAF4E7"
    ORANGE = "#E65100"
    SAFFRON = "#FF9933"
    WHITE = "#FFFFFF"
    BG = "#F3F7F1"
    CARD = "#FFFFFF"
    TEXT = "#1B1B1B"
    MUTED = "#647060"
    RED = "#C62828"
    BLUE = "#1565C0"
    BORDER = "#D5DED1"

    TITLE = ("Segoe UI", 24, "bold")
    H1 = ("Segoe UI", 18, "bold")
    H2 = ("Segoe UI", 13, "bold")
    NORMAL = ("Segoe UI", 10)
    SMALL = ("Segoe UI", 9)
    BUTTON = ("Segoe UI", 10, "bold")


class Market:
    """Prototype data layer using a local JSON file."""

    DATA_FOLDER = Path.home() / "AgroLink"
    DATA_FILE = DATA_FOLDER / "agrolink_data.json"

    def __init__(self):
        self.DATA_FOLDER.mkdir(parents=True, exist_ok=True)
        self.users = {}
        self.produce_listings = []
        self.incoming_crops = []
        self.orders = []
        self.transport_requests = []
        self.feedback = []
        self.next_id = 1
        self.next_order_id = 1
        self.load_data()


        if not self.produce_listings and not self.incoming_crops:
            self.produce_listings = [
                {
                    "id": self.new_id(),
                    "farmer": "Demo Farmer",
                    "item": "Tomatoes",
                    "price": 35.0,
                    "qty": 100.0,
                    "unit": "kg"
                },
                {
                    "id": self.new_id(),
                    "farmer": "Demo Farmer",
                    "item": "Potatoes",
                    "price": 28.0,
                    "qty": 200.0,
                    "unit": "kg"
                }
            ]
            self.incoming_crops = [
                {
                    "id": self.new_id(),
                    "farmer": "Demo Farmer",
                    "crop": "Wheat",
                    "qty": 500.0,
                    "unit": "kg",
                    "goal": "Milling"
                }
            ]
            self.save_data()


        if not self.feedback:
            self.feedback = [
                {
                    "id": self.new_id(),
                    "name": "Ramesh Yadav",
                    "role": "Farmer",
                    "rating": 5,
                    "feedback": (
                        "AgroLink let me sell my tomatoes straight to consumers "
                        "in my area. No middleman cut and I got a much better "
                        "price than at the local mandi."
                    )
                },
                {
                    "id": self.new_id(),
                    "name": "Priya Sharma",
                    "role": "Consumer",
                    "rating": 4,
                    "feedback": (
                        "Ordering fresh vegetables directly from a nearby farmer "
                        "felt great, and the local transport tracking gave a "
                        "clear delivery estimate. Would love more crop variety."
                    )
                },
                {
                    "id": self.new_id(),
                    "name": "Suresh Mills",
                    "role": "Processor",
                    "rating": 5,
                    "feedback": (
                        "Finding wheat batches ready for milling used to take "
                        "days of phone calls. With AgroLink I can see farmer "
                        "requests and MSP comparisons in one place."
                    )
                }
            ]
            self.save_data()

    def load_data(self):
        try:
            with open(self.DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.users = data.get("users", {})
            self.produce_listings = data.get("produce_listings", [])
            self.incoming_crops = data.get("incoming_crops", [])
            self.orders = data.get("orders", [])
            self.transport_requests = data.get("transport_requests", [])
            self.feedback = data.get("feedback", [])
            self.next_id = data.get("next_id", 1)
            self.next_order_id = data.get("next_order_id", 1)

        except (FileNotFoundError, json.JSONDecodeError, TypeError, ValueError):
            self.users = {}
            self.produce_listings = []
            self.incoming_crops = []
            self.orders = []
            self.transport_requests = []
            self.feedback = []
            self.next_id = 1
            self.next_order_id = 1

    def save_data(self):
        data = {
            "users": self.users,
            "produce_listings": self.produce_listings,
            "incoming_crops": self.incoming_crops,
            "orders": self.orders,
            "transport_requests": self.transport_requests,
            "feedback": self.feedback,
            "next_id": self.next_id,
            "next_order_id": self.next_order_id
        }

        try:

            self.DATA_FOLDER.mkdir(parents=True, exist_ok=True)

            with open(self.DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

        except OSError as error:
            messagebox.showerror(
                "Storage Error",
                "Could not save AgroLink data.\n\n"
                f"Please make sure the AgroLink folder is writable.\n\n{error}"
            )

    def new_id(self):
        value = self.next_id
        self.next_id += 1
        return value

    def new_order_id(self):
        value = self.next_order_id
        self.next_order_id += 1
        return value


    MSP_PER_QUINTAL = {
        "paddy": 2441,
        "paddy common": 2441,
        "paddy grade a": 2461,
        "jowar": 4023,
        "jowar hybrid": 4023,
        "jowar maldandi": 4073,
        "bajra": 2900,
        "ragi": 5205,
        "maize": 2410,
        "tur": 8450,
        "tur/arhar": 8450,
        "arhar": 8450,
        "moong": 8780,
        "urad": 8200,
        "groundnut": 7517,
        "groundnut-in-shell": 7517,
        "soyabean": 5708,
        "soybean": 5708,
        "sunflower": 8343,
        "sunflower seed": 8343,
        "sesamum": 10346,
        "sesame": 10346,
        "nigerseed": 10052,
        "cotton": 8267,
        "cotton medium staple": 8267,
        "cotton long staple": 8667,
        "wheat": 2585,
        "barley": 2150,
        "gram": 5875,
        "chana": 5875,
        "masur": 7000,
        "lentil": 7000,
        "lentil (masur)": 7000,
        "rapeseed": 6200,
        "mustard": 6200,
        "rapeseed/mustard": 6200,
        "safflower": 6540,
        "jute": 5925,
        "copra": 12027,
        "copra milling": 12027,
        "copra ball": 12500
    }

    @classmethod
    def get_msp(cls, crop):
        """Return MSP in rupees/kg for a supported crop, otherwise None."""
        name = re.sub(r"\s+", " ", str(crop).strip().lower())
        name = name.replace("_", " ")
        value = cls.MSP_PER_QUINTAL.get(name)

        if value is None:

            if "paddy" in name and "grade" not in name:
                value = cls.MSP_PER_QUINTAL["paddy"]
            elif "cotton" in name and "long" in name:
                value = cls.MSP_PER_QUINTAL["cotton long staple"]
            elif "cotton" in name:
                value = cls.MSP_PER_QUINTAL["cotton"]
            elif "mustard" in name or "rapeseed" in name:
                value = cls.MSP_PER_QUINTAL["mustard"]

        return None if value is None else value / 100.0

    @classmethod
    def price_vs_msp(cls, crop, price):
        """Return (MSP/kg, difference/kg, status text)."""
        msp = cls.get_msp(crop)
        if msp is None:
            return None, None, "MSP not notified"

        difference = float(price) - msp
        if abs(difference) < 0.005:
            status = "At MSP"
        elif difference > 0:
            status = f"₹{difference:.2f} above MSP"
        else:
            status = f"₹{abs(difference):.2f} below MSP"

        return msp, difference, status



def make_button(parent, text, command, bg=Theme.GREEN, width=18):
    button = Button(
        parent,
        text=text,
        command=command,
        font=Theme.BUTTON,
        bg=bg,
        fg=Theme.WHITE,
        activebackground=Theme.DARK_GREEN,
        activeforeground=Theme.WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=width,
        pady=7
    )

    def enter(_):
        button.config(bg=Theme.DARK_GREEN)

    def leave(_):
        button.config(bg=bg)

    button.bind("<Enter>", enter)
    button.bind("<Leave>", leave)
    return button


def make_card(parent):
    return Frame(
        parent,
        bg=Theme.CARD,
        highlightbackground=Theme.BORDER,
        highlightthickness=1,
        bd=0
    )


def make_scrollable_frame(parent, height, bg=Theme.CARD):
    """A fixed-height area that scrolls once its content grows taller
    than `height`. Put widgets inside the returned inner frame; the
    returned container is what you grid/pack into the page."""
    container = Frame(parent, bg=bg)
    container.grid_rowconfigure(0, weight=1)
    container.grid_columnconfigure(0, weight=1)

    canvas = Canvas(
        container, bg=bg, height=height,
        highlightthickness=0, bd=0
    )
    scrollbar = Scrollbar(container, orient="vertical", command=canvas.yview)
    inner = Frame(canvas, bg=bg)

    inner.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    window_id = canvas.create_window((0, 0), window=inner, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)


    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfig(window_id, width=event.width)
    )

    def _on_mousewheel(event):
        if event.num == 5 or event.delta < 0:
            canvas.yview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            canvas.yview_scroll(-1, "units")

    def _bind_scroll(_event):
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        canvas.bind_all("<Button-4>", _on_mousewheel)
        canvas.bind_all("<Button-5>", _on_mousewheel)

    def _unbind_scroll(_event):
        canvas.unbind_all("<MouseWheel>")
        canvas.unbind_all("<Button-4>")
        canvas.unbind_all("<Button-5>")

    canvas.bind("<Enter>", _bind_scroll)
    canvas.bind("<Leave>", _unbind_scroll)

    canvas.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")

    return container, inner


class NavBar(Frame):
    def __init__(self, parent, controller, title, back_command=None):
        super().__init__(parent, bg=Theme.DARK_GREEN, height=65)
        self.grid_propagate(False)

        if back_command:
            Button(
                self,
                text="←",
                command=back_command,
                font=("Segoe UI", 16, "bold"),
                bg=Theme.DARK_GREEN,
                fg=Theme.WHITE,
                activebackground=Theme.GREEN,
                activeforeground=Theme.WHITE,
                relief="flat",
                bd=0,
                cursor="hand2"
            ).grid(row=0, column=0, padx=(16, 8), pady=15)

            start_column = 1
        else:
            start_column = 0

        Label(
            self,
            text="🌾 AgroLink",
            font=Theme.H2,
            bg=Theme.DARK_GREEN,
            fg=Theme.WHITE
        ).grid(row=0, column=start_column, padx=8, pady=15, sticky="w")

        Label(
            self,
            text=" | " + title,
            font=Theme.NORMAL,
            bg=Theme.DARK_GREEN,
            fg=Theme.SAFFRON
        ).grid(row=0, column=start_column + 1, pady=15, sticky="w")

        self.user_label = Label(
            self,
            text="",
            font=Theme.SMALL,
            bg=Theme.DARK_GREEN,
            fg=Theme.WHITE
        )
        self.user_label.grid(row=0, column=2, padx=12, pady=15, sticky="e")

        Button(
            self,
            text="Logout",
            command=controller.logout,
            font=Theme.SMALL,
            bg=Theme.RED,
            fg=Theme.WHITE,
            activebackground="#8E1E1E",
            activeforeground=Theme.WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=12
        ).grid(row=0, column=3, padx=(0, 16), pady=15)

        self.grid_columnconfigure(2, weight=1)

    def set_user(self, username, role):
        self.user_label.config(text=f"{role}: {username}")



class AgroLinkApp(Tk):
    def __init__(self):
        super().__init__()

        self.title("AgroLink - Direct Farmer to Consumer Marketplace")
        self.geometry("1100x720")
        self.minsize(900, 650)
        self.configure(bg=Theme.BG)

        self.market = Market()
        self.current_role = ""
        self.current_user = None

        self.container = Frame(self, bg=Theme.BG)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid_rowconfigure(0, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for Screen in (
            WelcomeScreen,
            LoginScreen,
            RegisterScreen,
            FarmerDashboard,
            ConsumerDashboard,
            ProcessorDashboard
        ):
            frame = Screen(self.container, self)
            self.frames[Screen] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(WelcomeScreen)

    def show_frame(self, screen, role=None):
        if role:
            self.current_role = role

        frame = self.frames[screen]

        if hasattr(frame, "on_show"):
            frame.on_show()

        frame.tkraise()

    def logout(self):
        self.current_user = None
        self.current_role = ""
        self.show_frame(WelcomeScreen)



class WelcomeScreen(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller


        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)


        Frame(self, bg=Theme.SAFFRON, height=6).grid(
            row=0, column=0, sticky="ew"
        )
        Frame(self, bg=Theme.WHITE, height=4).grid(
            row=1, column=0, sticky="ew"
        )
        Frame(self, bg=Theme.GREEN, height=6).grid(
            row=2, column=0, sticky="ew"
        )


        content = Frame(self, bg=Theme.BG)
        content.grid(row=3, column=0, sticky="nsew", padx=35, pady=25)
        content.grid_columnconfigure(0, weight=1)

        Label(
            content,
            text="AgroLink",
            font=("Segoe UI", 28, "bold"),
            bg=Theme.BG,
            fg=Theme.DARK_GREEN
        ).grid(row=0, column=0, pady=(5, 2))

        Label(
            content,
            text="Direct Farmer to Consumer Marketplace",
            font=Theme.H1,
            bg=Theme.BG,
            fg=Theme.TEXT
        ).grid(row=1, column=0, pady=2)

        Label(
            content,
            text="Better prices for farmers • Fresh produce for consumers • Fewer middlemen",
            font=Theme.NORMAL,
            bg=Theme.BG,
            fg=Theme.MUTED
        ).grid(row=2, column=0, pady=(2, 20))

        # One simple card containing the three choices.
        card = make_card(content)
        card.grid(row=3, column=0, sticky="ew", padx=40, pady=5,
                  ipadx=15, ipady=18)

        card.grid_columnconfigure(0, weight=1)
        card.grid_columnconfigure(1, weight=1)
        card.grid_columnconfigure(2, weight=1)

        Label(
            card,
            text="Choose your role",
            font=Theme.H1,
            bg=Theme.CARD,
            fg=Theme.TEXT
        ).grid(row=0, column=0, columnspan=3, pady=(5, 18))

        roles = [
            ("Farmer", "Sell your produce directly", Theme.GREEN),
            ("Consumer", "Buy fresh produce directly", Theme.BLUE),
            ("Processor", "Connect with farmers", Theme.ORANGE)
        ]

        for column, (role, description, color) in enumerate(roles):
            role_card = Frame(
                card,
                bg=Theme.LIGHT_GREEN,
                highlightbackground=Theme.BORDER,
                highlightthickness=1
            )
            role_card.grid(
                row=1, column=column, sticky="nsew",
                padx=8, pady=5, ipadx=12, ipady=15
            )
            role_card.grid_columnconfigure(0, weight=1)

            Label(
                role_card,
                text=role,
                font=Theme.H1,
                bg=Theme.LIGHT_GREEN,
                fg=color
            ).grid(row=0, column=0, pady=(10, 6))

            Label(
                role_card,
                text=description,
                font=Theme.NORMAL,
                bg=Theme.LIGHT_GREEN,
                fg=Theme.MUTED,
                wraplength=210
            ).grid(row=1, column=0, pady=(0, 15))

            make_button(
                role_card,
                "Continue",
                lambda r=role: controller.show_frame(LoginScreen, r),
                bg=color,
                width=16
            ).grid(row=2, column=0, pady=(0, 8))

        # Small explanation for judges.
        info = Frame(content, bg=Theme.BG)
        info.grid(row=4, column=0, pady=(20, 0))
        info.grid_columnconfigure(0, weight=1)
        info.grid_columnconfigure(1, weight=1)
        info.grid_columnconfigure(2, weight=1)

        points = [
            ("1", "Farmer", "Lists produce and gets direct buyers"),
            ("2", "Consumer", "Finds produce and places an order"),
            ("3", "Processor", "Receives crop requirements")
        ]

        for column, (number, title, text) in enumerate(points):
            Label(
                info,
                text=number,
                font=("Segoe UI", 11, "bold"),
                bg=Theme.GREEN,
                fg=Theme.WHITE,
                width=3
            ).grid(row=0, column=column, padx=8, pady=(0, 4))

            Label(
                info,
                text=title,
                font=Theme.H2,
                bg=Theme.BG,
                fg=Theme.DARK_GREEN
            ).grid(row=1, column=column, padx=8, pady=2)

            Label(
                info,
                text=text,
                font=Theme.SMALL,
                bg=Theme.BG,
                fg=Theme.MUTED,
                wraplength=250
            ).grid(row=2, column=column, padx=8)

        # Feedback section on the main window: a button opens a popup to
        # submit feedback, and a wall below shows what others have said.
        feedback_card = make_card(content)
        feedback_card.grid(row=5, column=0, sticky="ew", padx=40, pady=(18, 12))
        feedback_card.grid_columnconfigure(0, weight=1)

        feedback_header = Frame(feedback_card, bg=Theme.CARD)
        feedback_header.grid(row=0, column=0, sticky="ew", padx=15, pady=(10, 5))
        feedback_header.grid_columnconfigure(0, weight=1)

        Label(
            feedback_header,
            text="💬 What People Are Saying",
            font=Theme.H2,
            bg=Theme.CARD,
            fg=Theme.DARK_GREEN
        ).grid(row=0, column=0, sticky="w")

        make_button(
            feedback_header,
            "Give Feedback",
            self.open_feedback_window,
            bg=Theme.GREEN,
            width=16
        ).grid(row=0, column=1, sticky="e")

        self.feedback_scroll, self.feedback_wall = make_scrollable_frame(
            feedback_card, height=170
        )
        self.feedback_scroll.grid(row=1, column=0, sticky="ew", padx=15, pady=(4, 14))
        self.feedback_wall.grid_columnconfigure(0, weight=1)

        self.refresh_feedback_wall()

    def open_feedback_window(self):
        FeedbackWindow(self, self.controller, self.refresh_feedback_wall)

    def refresh_feedback_wall(self):
        for widget in self.feedback_wall.winfo_children():
            widget.destroy()

        feedback_list = self.controller.market.feedback

        if not feedback_list:
            Label(
                self.feedback_wall,
                text="No feedback yet. Be the first to share your experience!",
                font=Theme.NORMAL,
                bg=Theme.CARD,
                fg=Theme.MUTED,
                pady=10
            ).grid(row=0, column=0, sticky="ew")
            return

        # Newest feedback first. The wall itself is a fixed-height,
        # scrollable area, so every entry is listed here, not just a few.
        for row, entry in enumerate(reversed(feedback_list)):
            note = Frame(
                self.feedback_wall,
                bg=Theme.LIGHT_GREEN,
                highlightbackground=Theme.BORDER,
                highlightthickness=1
            )
            note.grid(row=row, column=0, sticky="ew", pady=4)
            note.grid_columnconfigure(1, weight=1)

            stars = "⭐" * int(entry.get("rating", 5))
            name = entry.get("name") or "Anonymous"
            role = entry.get("role") or "Guest"

            Label(
                note,
                text=f'{name} · {role}',
                font=Theme.H2,
                bg=Theme.LIGHT_GREEN,
                fg=Theme.DARK_GREEN,
                anchor="w"
            ).grid(row=0, column=0, sticky="w", padx=12, pady=(8, 0))

            Label(
                note,
                text=stars,
                font=Theme.NORMAL,
                bg=Theme.LIGHT_GREEN,
                fg=Theme.SAFFRON,
                anchor="e"
            ).grid(row=0, column=1, sticky="e", padx=12, pady=(8, 0))

            Label(
                note,
                text=entry.get("feedback", ""),
                font=Theme.SMALL,
                bg=Theme.LIGHT_GREEN,
                fg=Theme.TEXT,
                anchor="w",
                justify="left",
                wraplength=680
            ).grid(row=1, column=0, columnspan=2, sticky="ew", padx=12, pady=(2, 8))


# ============================================================
# Feedback
# ============================================================

class FeedbackWindow(Toplevel):
    """Popup used to collect a piece of feedback, which is then stored
    in Market.feedback so every visitor's feedback wall can show it."""

    ROLES = ["Farmer", "Consumer", "Processor", "Guest"]
    RATINGS = ["5 - Excellent", "4 - Good", "3 - Okay", "2 - Poor", "1 - Bad"]

    def __init__(self, parent, controller, on_saved):
        super().__init__(parent)

        self.controller = controller
        self.on_saved = on_saved

        self.title("AgroLink - Share Feedback")
        self.geometry("420x480")
        self.resizable(False, False)
        self.configure(bg=Theme.CARD)
        self.transient(parent)
        self.grab_set()

        Label(
            self,
            text="💬 Share Your Feedback",
            font=Theme.H1,
            bg=Theme.CARD,
            fg=Theme.DARK_GREEN
        ).grid(row=0, column=0, columnspan=2, pady=(20, 4))

        Label(
            self,
            text="Tell other farmers, consumers and processors how\n"
                 "AgroLink worked for you.",
            font=Theme.SMALL,
            bg=Theme.CARD,
            fg=Theme.MUTED,
            justify="center"
        ).grid(row=1, column=0, columnspan=2, pady=(0, 14))

        Label(
            self,
            text="Your Name",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=2, column=0, sticky="w", padx=20, pady=7)

        self.name_entry = Entry(
            self, font=Theme.NORMAL, width=25, relief="solid", bd=1
        )
        default_name = getattr(controller, "current_user", None)
        if default_name:
            self.name_entry.insert(0, default_name)
        self.name_entry.grid(row=2, column=1, padx=20, pady=7, ipady=4)

        Label(
            self,
            text="I am a...",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=3, column=0, sticky="w", padx=20, pady=7)

        self.role_var = StringVar(value=self.ROLES[0])
        role_menu = OptionMenu(self, self.role_var, *self.ROLES)
        role_menu.config(
            font=Theme.NORMAL,
            bg=Theme.WHITE,
            fg=Theme.TEXT,
            relief="solid",
            bd=1,
            width=20,
            highlightthickness=0
        )
        role_menu.grid(row=3, column=1, padx=20, pady=7, sticky="w")

        Label(
            self,
            text="Rating",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=4, column=0, sticky="w", padx=20, pady=7)

        self.rating_var = StringVar(value=self.RATINGS[0])
        rating_menu = OptionMenu(self, self.rating_var, *self.RATINGS)
        rating_menu.config(
            font=Theme.NORMAL,
            bg=Theme.WHITE,
            fg=Theme.TEXT,
            relief="solid",
            bd=1,
            width=20,
            highlightthickness=0
        )
        rating_menu.grid(row=4, column=1, padx=20, pady=7, sticky="w")

        Label(
            self,
            text="Your Feedback",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=5, column=0, sticky="nw", padx=20, pady=7)

        self.feedback_text = Text(
            self,
            font=Theme.NORMAL,
            width=24,
            height=6,
            relief="solid",
            bd=1,
            wrap="word"
        )
        self.feedback_text.grid(row=5, column=1, padx=20, pady=7, sticky="ew")

        buttons = Frame(self, bg=Theme.CARD)
        buttons.grid(row=6, column=0, columnspan=2, pady=(14, 18))

        make_button(
            buttons,
            "Submit Feedback",
            self.save,
            bg=Theme.GREEN,
            width=20
        ).grid(row=0, column=0, padx=6)

        Button(
            buttons,
            text="Cancel",
            command=self.destroy,
            font=Theme.BUTTON,
            bg=Theme.CARD,
            fg=Theme.RED,
            relief="flat",
            bd=0,
            cursor="hand2"
        ).grid(row=0, column=1, padx=6, ipadx=12, ipady=7)

    def save(self):
        name = self.name_entry.get().strip() or "Anonymous"
        role = self.role_var.get()
        rating_text = self.rating_var.get()
        feedback_text = self.feedback_text.get("1.0", "end").strip()

        if not feedback_text:
            messagebox.showwarning(
                "Feedback required",
                "Please write a few words of feedback before submitting.",
                parent=self
            )
            return

        rating = int(rating_text.split(" - ")[0])

        market = self.controller.market
        market.feedback.append({
            "id": market.new_id(),
            "name": name,
            "role": role,
            "rating": rating,
            "feedback": feedback_text
        })
        market.save_data()

        self.on_saved()

        messagebox.showinfo(
            "Thank you",
            "Your feedback has been submitted and is now visible "
            "to other AgroLink users.",
            parent=self
        )

        self.destroy()


# ============================================================
# Login
# ============================================================

class LoginScreen(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller

        self.navbar = NavBar(
            self,
            controller,
            "Login",
            lambda: controller.show_frame(WelcomeScreen)
        )
        self.navbar.grid(row=0, column=0, sticky="ew")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        body = Frame(self, bg=Theme.BG)
        body.grid(row=1, column=0, sticky="nsew")
        body.grid_columnconfigure(0, weight=1)

        self.role_label = Label(
            body,
            text="",
            font=Theme.H2,
            bg=Theme.BG,
            fg=Theme.GREEN
        )
        self.role_label.grid(row=0, column=0, pady=(55, 12))

        card = make_card(body)
        card.grid(row=1, column=0, padx=30, pady=10, ipadx=35, ipady=25)

        Label(
            card,
            text="Login to AgroLink",
            font=Theme.H1,
            bg=Theme.CARD
        ).grid(row=0, column=0, columnspan=2, pady=(5, 20))

        Label(card, text="Username", font=Theme.NORMAL, bg=Theme.CARD).grid(
            row=1, column=0, sticky="w", padx=12, pady=(5, 3)
        )

        self.username = Entry(card, font=Theme.NORMAL, width=30, relief="solid", bd=1)
        self.username.grid(row=2, column=0, columnspan=2, padx=12, pady=(0, 10), ipady=5)

        Label(card, text="Password", font=Theme.NORMAL, bg=Theme.CARD).grid(
            row=3, column=0, sticky="w", padx=12, pady=(5, 3)
        )

        self.password = Entry(
            card,
            font=Theme.NORMAL,
            width=30,
            show="*",
            relief="solid",
            bd=1
        )
        self.password.grid(row=4, column=0, columnspan=2, padx=12, pady=(0, 16), ipady=5)
        self.password.bind("<Return>", lambda event: self.login())

        make_button(card, "Login", self.login, width=23).grid(
            row=5, column=0, columnspan=2, padx=12, pady=(2, 10)
        )

        Button(
            card,
            text="New user? Register here",
            command=lambda: controller.show_frame(
                RegisterScreen, controller.current_role
            ),
            font=Theme.SMALL,
            bg=Theme.CARD,
            fg=Theme.BLUE,
            activeforeground=Theme.DARK_GREEN,
            relief="flat",
            bd=0,
            cursor="hand2"
        ).grid(row=6, column=0, columnspan=2, pady=(2, 5))

    def on_show(self):
        self.role_label.config(
            text=f"Signing in as: {self.controller.current_role}"
        )
        self.username.delete(0, END)
        self.password.delete(0, END)
        self.username.focus_set()

    def login(self):
        username = self.username.get().strip()
        password = self.password.get()
        role = self.controller.current_role

        if not username or not password:
            messagebox.showwarning(
                "Missing information",
                "Please enter both username and password."
            )
            return

        user = self.controller.market.users.get(username)

        if user is None:
            messagebox.showerror(
                "Not registered",
                "No account was found with this username.\nPlease register first."
            )
            return

        if user["password"] != password:
            messagebox.showerror("Login failed", "Incorrect password.")
            return

        if user["role"] != role:
            messagebox.showerror(
                "Wrong role",
                f"This account is registered as {user['role']}."
            )
            return

        self.controller.current_user = username

        if role == "Farmer":
            self.controller.show_frame(FarmerDashboard)
        elif role == "Consumer":
            self.controller.show_frame(ConsumerDashboard)
        else:
            self.controller.show_frame(ProcessorDashboard)


# ============================================================
# Registration
# ============================================================

class RegisterScreen(Frame):
    FIELDS = [
        "Full Name", "Mobile Number", "Username", "Email",
        "Address", "Village/City", "District", "State",
        "PIN Code", "Password", "Confirm Password"
    ]

    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller
        self.entries = {}

        self.navbar = NavBar(
            self, controller, "Registration",
            lambda: controller.show_frame(LoginScreen, controller.current_role)
        )
        self.navbar.grid(row=0, column=0, sticky="ew")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        body = Frame(self, bg=Theme.BG)
        body.grid(row=1, column=0, sticky="nsew", padx=30, pady=12)
        body.grid_columnconfigure(0, weight=1)
        body.grid_rowconfigure(2, weight=1)

        Label(body, text="Create your AgroLink account", font=Theme.H1,
              bg=Theme.BG, fg=Theme.DARK_GREEN).grid(
                  row=0, column=0, pady=(2, 2))

        self.role_label = Label(body, text="", font=Theme.NORMAL,
                                bg=Theme.BG, fg=Theme.MUTED)
        self.role_label.grid(row=1, column=0, pady=(0, 8))

        # Scrollable form made only from Tkinter widgets.
        canvas = Canvas(body, bg=Theme.BG, highlightthickness=0)
        canvas.grid(row=2, column=0, sticky="nsew")
        scrollbar = Scrollbar(body, orient="vertical", command=canvas.yview)
        scrollbar.grid(row=2, column=1, sticky="ns")
        canvas.configure(yscrollcommand=scrollbar.set)

        form = Frame(canvas, bg=Theme.BG)
        window_id = canvas.create_window((0, 0), window=form, anchor="n")

        form.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(window_id, width=e.width))

        card = make_card(form)
        card.grid(row=0, column=0, padx=10, pady=5, sticky="ew", ipadx=24, ipady=16)
        card.grid_columnconfigure(1, weight=1)
        card.grid_columnconfigure(3, weight=1)

        sections = [
            (0, 0, "PERSONAL INFORMATION"),
            (0, 2, "CONTACT & LOCATION"),
            (5, 0, "ACCOUNT SECURITY")
        ]
        for row, col, title in sections:
            Label(card, text=title, font=Theme.SMALL, bg=Theme.CARD,
                  fg=Theme.GREEN).grid(row=row, column=col, columnspan=2,
                                       sticky="w", padx=10, pady=(10, 6))

        field_positions = [
            ("Full Name", 1, 0), ("Mobile Number", 1, 2),
            ("Username", 2, 0), ("Email", 2, 2),
            ("Address", 3, 0), ("Village/City", 3, 2),
            ("District", 4, 0), ("State", 4, 2),
            ("PIN Code", 5, 0), ("Password", 6, 0),
            ("Confirm Password", 6, 2)
        ]

        for field, row, col in field_positions:
            Label(card, text=field, font=Theme.NORMAL, bg=Theme.CARD,
                  fg=Theme.TEXT, anchor="w").grid(
                      row=row + (1 if row >= 5 and col == 0 else 0),
                      column=col, sticky="w", padx=(10, 8), pady=6)

            actual_row = row + (1 if row >= 5 and col == 0 else 0)
            entry = Entry(
                card, font=Theme.NORMAL, width=27, relief="solid", bd=1,
                show="*" if field in ("Password", "Confirm Password") else ""
            )
            entry.grid(row=actual_row, column=col + 1, sticky="ew",
                       padx=(0, 12), pady=6, ipady=4)
            self.entries[field] = entry

        # Move State and PIN slightly so the visual grouping remains clean.
        # The State field is a plain Entry to keep the application ttk-free.

        button_row = 8
        Frame(card, bg=Theme.BORDER, height=1).grid(
            row=button_row, column=0, columnspan=4, sticky="ew", padx=10, pady=(12, 8)
        )

        make_button(card, "✓ Create Account", self.register, width=24).grid(
            row=button_row + 1, column=0, columnspan=4, pady=(8, 6)
        )

        Button(card, text="← Back to Login",
               command=lambda: controller.show_frame(LoginScreen, controller.current_role),
               font=Theme.SMALL, bg=Theme.CARD, fg=Theme.BLUE,
               relief="flat", bd=0, cursor="hand2").grid(
                   row=button_row + 2, column=0, columnspan=4, pady=(0, 8))

        Label(card, text="Your registration details will be saved automatically.",
              font=Theme.SMALL, bg=Theme.CARD, fg=Theme.MUTED).grid(
                  row=button_row + 3, column=0, columnspan=4, pady=(0, 4))

    def on_show(self):
        self.role_label.config(text=f"Registering as: {self.controller.current_role}")
        for entry in self.entries.values():
            entry.delete(0, END)

    def register(self):
        values = {field: entry.get().strip() for field, entry in self.entries.items()}

        for field, value in values.items():
            if not value:
                messagebox.showwarning("Incomplete form", f"Please enter {field}.")
                self.entries[field].focus_set()
                return

        if not re.fullmatch(r"[A-Za-z ]{2,}", values["Full Name"]):
            messagebox.showerror("Invalid name", "Full Name should contain letters and spaces only.")
            return
        if not re.fullmatch(r"[0-9]{10}", values["Mobile Number"]):
            messagebox.showerror("Invalid mobile number", "Enter a valid 10-digit mobile number.")
            return
        if not re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", values["Email"]):
            messagebox.showerror("Invalid email", "Enter a valid email address.")
            return
        if not re.fullmatch(r"[0-9]{6}", values["PIN Code"]):
            messagebox.showerror("Invalid PIN", "PIN Code must contain exactly 6 digits.")
            return
        if len(values["Password"]) < 6:
            messagebox.showerror("Weak password", "Password must contain at least 6 characters.")
            return
        if values["Password"] != values["Confirm Password"]:
            messagebox.showerror("Password mismatch", "Password and Confirm Password do not match.")
            return

        username = values["Username"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]{3,30}", username):
            messagebox.showerror("Invalid username",
                                 "Username can contain letters, numbers, _, . and - only.")
            return

        market = self.controller.market
        if username in market.users:
            messagebox.showerror("Username already exists", "Please choose another username.")
            return

        profile = dict(values)
        profile.pop("Confirm Password")

        market.users[username] = {
            "password": values["Password"],
            "role": self.controller.current_role,
            "profile": profile,
            "activity": {
                "listed_products": [],
                "processing_requests": [],
                "orders": [],
                "total_sales": 0,
                "total_spent": 0
            }
        }
        market.save_data()

        messagebox.showinfo(
            "Registration successful",
            "Your AgroLink account has been created and saved successfully.\n\n"
            "You can now log in with your username and password."
        )
        self.controller.show_frame(LoginScreen, self.controller.current_role)


# ============================================================
# Farmer Dashboard
# ============================================================

class FarmerDashboard(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller

        self.navbar = NavBar(self, controller, "Farmer Dashboard")
        self.navbar.grid(row=0, column=0, sticky="ew")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        body = Frame(self, bg=Theme.BG)
        body.grid(row=1, column=0, sticky="nsew", padx=20, pady=16)
        body.grid_rowconfigure(1, weight=1)
        body.grid_rowconfigure(3, weight=1)
        body.grid_columnconfigure(0, weight=1)

        Label(
            body,
            text="👨‍🌾 Farmer Dashboard",
            font=Theme.H1,
            bg=Theme.BG,
            fg=Theme.DARK_GREEN
        ).grid(row=0, column=0, sticky="w", pady=(0, 4))

        Label(
            body,
            text="Sell directly to consumers and send crops for processing",
            font=Theme.NORMAL,
            bg=Theme.BG,
            fg=Theme.MUTED
        ).grid(row=0, column=0, sticky="e", pady=(0, 4))

        # ------------------ Sell section ------------------
        listing_card = make_card(body)
        listing_card.grid(row=1, column=0, sticky="nsew", pady=(10, 10))
        listing_card.grid_rowconfigure(1, weight=1)
        listing_card.grid_columnconfigure(0, weight=1)

        Label(
            listing_card,
            text="Produce for Sale",
            font=Theme.H2,
            bg=Theme.CARD,
            fg=Theme.GREEN
        ).grid(row=0, column=0, sticky="w", padx=14, pady=(10, 3))

        self.listing_rows = Frame(listing_card, bg=Theme.WHITE)
        self.listing_rows.grid(row=1, column=0, sticky="nsew", padx=12, pady=7)
        for col in range(7):
            self.listing_rows.grid_columnconfigure(col, weight=1)

        sell_headings = [
            "Crop", "Price / kg", "Quantity", "MSP / kg",
            "Difference", "MSP Status", "Action"
        ]
        for col, heading in enumerate(sell_headings):
            Label(
                self.listing_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.GREEN,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        make_button(
            listing_card, "+ Add Produce", self.open_add_produce,
            width=20
        ).grid(row=2, column=0, padx=14, pady=(2, 12), sticky="w")

        # ------------------ Processing section ------------------
        factory_card = make_card(body)
        factory_card.grid(row=3, column=0, sticky="nsew", pady=(0, 4))
        factory_card.grid_rowconfigure(1, weight=1)
        factory_card.grid_columnconfigure(0, weight=1)

        Label(
            factory_card,
            text="Crops Sent for Processing",
            font=Theme.H2,
            bg=Theme.CARD,
            fg=Theme.ORANGE
        ).grid(row=0, column=0, sticky="w", padx=14, pady=(10, 3))

        self.request_rows = Frame(factory_card, bg=Theme.WHITE)
        self.request_rows.grid(row=1, column=0, sticky="nsew", padx=12, pady=7)
        for col in range(7):
            self.request_rows.grid_columnconfigure(col, weight=1)

        process_headings = [
            "Crop", "Quantity", "Processing", "MSP / kg",
            "Expected / kg", "MSP Status", "Action"
        ]
        for col, heading in enumerate(process_headings):
            Label(
                self.request_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.ORANGE,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        make_button(
            factory_card, "+ Send Crop for Processing",
            self.open_add_request, bg=Theme.ORANGE, width=26
        ).grid(row=2, column=0, padx=14, pady=(2, 12), sticky="w")

    def on_show(self):
        self.navbar.set_user(self.controller.current_user, "Farmer")
        self.refresh()

    def _clear_rows(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def _status_widget(self, parent, text, row, column, bg):
        if "above" in text.lower() or text == "At MSP":
            fg = Theme.GREEN
        elif "below" in text.lower():
            fg = Theme.RED
        else:
            fg = Theme.MUTED

        Label(
            parent,
            text=text,
            font=Theme.SMALL,
            bg=bg,
            fg=fg,
            anchor="center",
            wraplength=130,
            pady=7
        ).grid(row=row, column=column, sticky="ew", padx=1, pady=1)

    def refresh(self):
        me = self.controller.current_user
        market = self.controller.market

        # -------- Produce for sale --------
        self._clear_rows(self.listing_rows)

        headings = [
            "Crop", "Price / kg", "Quantity", "MSP / kg",
            "Difference", "MSP Status", "Action"
        ]
        for col, heading in enumerate(headings):
            Label(
                self.listing_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.GREEN,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        my_listings = [
            item for item in market.produce_listings
            if item["farmer"] == me
        ]

        if not my_listings:
            Label(
                self.listing_rows,
                text="No produce listed yet. Click '+ Add Produce' to start selling.",
                font=Theme.NORMAL,
                bg=Theme.WHITE,
                fg=Theme.MUTED,
                pady=14
            ).grid(row=1, column=0, columnspan=7, sticky="ew")
        else:
            for row, item in enumerate(my_listings, start=1):
                bg = Theme.LIGHT_GREEN if row % 2 else Theme.WHITE
                msp, difference, status = market.price_vs_msp(
                    item["item"], item["price"]
                )

                values = [
                    item["item"],
                    f'₹{item["price"]:.2f}',
                    f'{item["qty"]:g} {item["unit"]}',
                    f'₹{msp:.2f}' if msp is not None else "—",
                    (
                        f'+₹{difference:.2f}'
                        if difference is not None and difference > 0
                        else f'₹{difference:.2f}'
                        if difference is not None
                        else "—"
                    ),
                    status,
                    "Listed"
                ]

                for col, value in enumerate(values):
                    Label(
                        self.listing_rows,
                        text=value,
                        font=Theme.SMALL,
                        bg=bg,
                        fg=Theme.TEXT,
                        anchor="center",
                        wraplength=130,
                        pady=7
                    ).grid(
                        row=row, column=col, sticky="ew",
                        padx=1, pady=1
                    )

                if status == "At MSP" or "above" in status.lower():
                    status_fg = Theme.GREEN
                elif "below" in status.lower():
                    status_fg = Theme.RED
                else:
                    status_fg = Theme.MUTED

                self.listing_rows.grid_slaves(
                    row=row, column=5
                )[0].config(fg=status_fg)

        # -------- Crops sent for processing --------
        self._clear_rows(self.request_rows)

        headings = [
            "Crop", "Quantity", "Processing", "MSP / kg",
            "Expected / kg", "MSP Status", "Action"
        ]
        for col, heading in enumerate(headings):
            Label(
                self.request_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.ORANGE,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        my_requests = [
            req for req in market.incoming_crops
            if req["farmer"] == me
        ]

        if not my_requests:
            Label(
                self.request_rows,
                text="No processing requests yet. Send a crop to a processor.",
                font=Theme.NORMAL,
                bg=Theme.WHITE,
                fg=Theme.MUTED,
                pady=14
            ).grid(row=1, column=0, columnspan=7, sticky="ew")
        else:
            for row, req in enumerate(my_requests, start=1):
                bg = Theme.LIGHT_GREEN if row % 2 else Theme.WHITE
                expected_price = req.get("expected_price")

                if expected_price is not None:
                    msp, difference, status = market.price_vs_msp(
                        req["crop"], expected_price
                    )
                else:
                    msp = market.get_msp(req["crop"])
                    difference = None
                    status = "Expected price not set"

                values = [
                    req["crop"],
                    f'{req["qty"]:g} {req["unit"]}',
                    req["goal"],
                    f'₹{msp:.2f}' if msp is not None else "—",
                    (
                        f'₹{expected_price:.2f}'
                        if expected_price is not None else "—"
                    ),
                    status,
                    "Sent"
                ]

                for col, value in enumerate(values):
                    Label(
                        self.request_rows,
                        text=value,
                        font=Theme.SMALL,
                        bg=bg,
                        fg=Theme.TEXT,
                        anchor="center",
                        wraplength=130,
                        pady=7
                    ).grid(
                        row=row, column=col, sticky="ew",
                        padx=1, pady=1
                    )

                if "above" in status.lower() or status == "At MSP":
                    status_fg = Theme.GREEN
                elif "below" in status.lower():
                    status_fg = Theme.RED
                else:
                    status_fg = Theme.MUTED

                self.request_rows.grid_slaves(
                    row=row, column=5
                )[0].config(fg=status_fg)

    def open_add_produce(self):
        AddProduceDialog(self, self.controller, self.refresh)

    def open_add_request(self):
        AddPickupDialog(self, self.controller, self.refresh)


# ============================================================
# Add Produce
# ============================================================

class AddProduceDialog(Toplevel):
    def __init__(self, parent, controller, on_saved):
        super().__init__(parent)

        self.controller = controller
        self.on_saved = on_saved

        self.title("List Fresh Produce")
        self.geometry("390x390")
        self.resizable(False, False)
        self.configure(bg=Theme.CARD)
        self.transient(parent)
        self.grab_set()

        Label(
            self,
            text="List Fresh Produce",
            font=Theme.H1,
            bg=Theme.CARD,
            fg=Theme.GREEN
        ).grid(row=0, column=0, columnspan=2, pady=(20, 15))

        fields = [
            ("Crop / Item Name", ""),
            ("Price per unit (₹)", ""),
            ("Quantity available", ""),
            ("Unit", "kg")
        ]

        self.entries = {}

        for row, (label, default) in enumerate(fields, start=1):
            Label(
                self,
                text=label,
                font=Theme.NORMAL,
                bg=Theme.CARD
            ).grid(row=row, column=0, sticky="w", padx=20, pady=7)

            entry = Entry(
                self,
                font=Theme.NORMAL,
                width=25,
                relief="solid",
                bd=1
            )
            entry.grid(row=row, column=1, padx=20, pady=7, ipady=4)

            if default:
                entry.insert(0, default)

            self.entries[label] = entry

        button_row = len(fields) + 1
        make_button(
            self,
            "Submit Listing",
            self.save,
            width=22
        ).grid(row=button_row, column=0, columnspan=2, pady=(18, 12))

    def save(self):
        item = self.entries["Crop / Item Name"].get().strip()
        price = self.entries["Price per unit (₹)"].get().strip()
        qty = self.entries["Quantity available"].get().strip()
        unit = self.entries["Unit"].get().strip() or "kg"

        if not item or not price or not qty:
            messagebox.showwarning(
                "Incomplete",
                "Please fill all produce details.",
                parent=self
            )
            return

        try:
            price_value = float(price)
            qty_value = float(qty)

            if price_value <= 0 or qty_value <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid values",
                "Price and quantity must be positive numbers.",
                parent=self
            )
            return

        market = self.controller.market

        listing = {
            "id": market.new_id(),
            "farmer": self.controller.current_user,
            "item": item,
            "price": price_value,
            "qty": qty_value,
            "unit": unit
        }
        market.produce_listings.append(listing)

        farmer_data = market.users.get(self.controller.current_user)
        if farmer_data is not None:
            farmer_data.setdefault("activity", {
                "listed_products": [],
                "processing_requests": [],
                "orders": [],
                "total_sales": 0,
                "total_spent": 0
            })
            farmer_data["activity"]["listed_products"].append({
                "id": listing["id"],
                "item": listing["item"],
                "price": listing["price"],
                "quantity": listing["qty"],
                "unit": listing["unit"]
            })

        market.save_data()

        self.on_saved()

        messagebox.showinfo(
            "Listing submitted",
            "Your produce is now available in the consumer marketplace.",
            parent=self
        )

        self.destroy()


# ============================================================
# Pickup Request
# ============================================================

class AddPickupDialog(Toplevel):
    def __init__(self, parent, controller, on_saved):
        super().__init__(parent)

        self.controller = controller
        self.on_saved = on_saved

        self.title("Request Factory Pickup")
        self.geometry("430x450")
        self.resizable(False, False)
        self.configure(bg=Theme.CARD)
        self.transient(parent)
        self.grab_set()

        Label(
            self,
            text="Request Factory Pickup",
            font=Theme.H1,
            bg=Theme.CARD,
            fg=Theme.ORANGE
        ).grid(row=0, column=0, columnspan=2, pady=(20, 15))

        fields = [
            ("Crop", ""),
            ("Quantity", ""),
            ("Unit", "kg"),
            ("Processing needed", "Milling"),
            ("Expected price / kg (₹)", "")
        ]

        self.entries = {}

        for row, (label, default) in enumerate(fields, start=1):
            Label(
                self,
                text=label,
                font=Theme.NORMAL,
                bg=Theme.CARD
            ).grid(row=row, column=0, sticky="w", padx=20, pady=7)

            entry = Entry(
                self,
                font=Theme.NORMAL,
                width=25,
                relief="solid",
                bd=1
            )
            entry.grid(row=row, column=1, padx=20, pady=7, ipady=4)

            if default:
                entry.insert(0, default)

            self.entries[label] = entry

        button_row = len(fields) + 1
        make_button(
            self,
            "Submit Request",
            self.save,
            bg=Theme.ORANGE,
            width=22
        ).grid(row=button_row, column=0, columnspan=2, pady=(18, 12))

    def save(self):
        crop = self.entries["Crop"].get().strip()
        qty = self.entries["Quantity"].get().strip()
        unit = self.entries["Unit"].get().strip() or "kg"
        goal = self.entries["Processing needed"].get().strip() or "Processing"
        expected_price = self.entries["Expected price / kg (₹)"].get().strip()

        if not crop or not qty or not expected_price:
            messagebox.showwarning(
                "Incomplete",
                "Please enter crop, quantity and expected price.",
                parent=self
            )
            return

        try:
            qty_value = float(qty)
            expected_price_value = float(expected_price)

            if qty_value <= 0 or expected_price_value <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid values",
                "Quantity and expected price must be positive numbers.",
                parent=self
            )
            return

        market = self.controller.market
        request = {
            "id": market.new_id(),
            "farmer": self.controller.current_user,
            "crop": crop,
            "qty": qty_value,
            "unit": unit,
            "goal": goal,
            "expected_price": expected_price_value
        }
        market.incoming_crops.append(request)

        farmer_data = market.users.get(self.controller.current_user)
        if farmer_data is not None:
            farmer_data.setdefault("activity", {
                "listed_products": [],
                "processing_requests": [],
                "orders": [],
                "total_sales": 0,
                "total_spent": 0
            })
            farmer_data["activity"]["processing_requests"].append({
                "id": request["id"],
                "crop": request["crop"],
                "quantity": request["qty"],
                "unit": request["unit"],
                "processing": request["goal"],
                "expected_price": request["expected_price"]
            })

        market.save_data()

        self.on_saved()

        messagebox.showinfo(
            "Request submitted",
            "Your factory pickup request has been submitted.",
            parent=self
        )

        self.destroy()


# ============================================================
# Simple 3-Step Payment Window
# ============================================================

class SimplePaymentWindow(Toplevel):
    def __init__(self, parent, controller, listing, quantity, total, success_callback):
        super().__init__(parent)
        self.controller = controller
        self.listing = listing
        self.quantity = quantity
        self.total = total
        self.success_callback = success_callback

        self.title("AgroLink Payment")
        self.geometry("430x330")
        self.resizable(False, False)
        self.configure(bg=Theme.CARD)
        self.transient(parent)
        self.grab_set()

        self.step_label = Label(
            self, text="Step 1 of 3", font=Theme.SMALL,
            bg=Theme.CARD, fg=Theme.MUTED
        )
        self.step_label.grid(row=0, column=0, columnspan=2, pady=(18, 5))

        self.title_label = Label(
            self, text="Pay for your order", font=Theme.H1,
            bg=Theme.CARD, fg=Theme.GREEN
        )
        self.title_label.grid(row=1, column=0, columnspan=2, pady=5)

        self.info_label = Label(
            self, text="", font=Theme.NORMAL, bg=Theme.CARD,
            fg=Theme.TEXT, justify="center"
        )
        self.info_label.grid(row=2, column=0, columnspan=2, padx=20, pady=18)

        self.pay_button = make_button(
            self, "Pay Now", self.start_processing,
            bg=Theme.GREEN, width=18
        )
        self.pay_button.grid(row=3, column=0, padx=8, pady=10)

        self.cancel_button = Button(
            self, text="Cancel", command=self.cancel_payment,
            font=Theme.BUTTON, bg=Theme.CARD, fg=Theme.RED,
            relief="flat", bd=0, cursor="hand2"
        )
        self.cancel_button.grid(row=3, column=1, padx=8, pady=10)

        self.show_pay_step()

    def show_pay_step(self):
        self.step_label.config(text="Step 1 of 3")
        self.title_label.config(text="Pay for your order", fg=Theme.GREEN)
        self.info_label.config(
            text=f'Product: {self.listing["item"]}\n'
                 f'Quantity: {self.quantity:g} {self.listing["unit"]}\n'
                 f'Amount: ₹{self.total:.2f}\n\n'
                 "Click Pay Now to continue."
        )
        self.pay_button.config(text=f"Pay ₹{self.total:.2f}", state=NORMAL)
        self.cancel_button.config(state=NORMAL)

    def start_processing(self):
        self.step_label.config(text="Step 2 of 3")
        self.title_label.config(text="Processing Payment...", fg=Theme.BLUE)
        self.info_label.config(
            text="Please wait...\n\nAgroLink is processing your payment."
        )
        self.pay_button.config(state=DISABLED)
        self.cancel_button.config(state=DISABLED)

        # after() keeps the demo simple: no extra module is needed.
        self.after(1800, self.finish_payment)

    def finish_payment(self):
        # Check the product again before declaring the demo payment successful.
        if self.listing not in self.controller.market.produce_listings:
            self.step_label.config(text="Step 3 of 3")
            self.title_label.config(text="Payment Not Completed", fg=Theme.RED)
            self.info_label.config(
                text="Sorry, this product is no longer available.\n\n"
                     "No order was placed."
            )
            self.pay_button.config(text="Payment Failed", state=DISABLED)
            self.cancel_button.config(text="Close", state=NORMAL, command=self.destroy)
            return

        self.step_label.config(text="Step 3 of 3")
        self.title_label.config(text="Payment Successful ✓", fg=Theme.GREEN)
        self.info_label.config(
            text=f'Payment of ₹{self.total:.2f} was successful!\n\n'
                 "Your order is being placed with the farmer."
        )
        self.pay_button.config(text="Payment Done", state=DISABLED)
        self.cancel_button.config(text="Close", state=NORMAL, command=self.complete_order)

    def complete_order(self):
        self.destroy()
        self.success_callback(
            self.listing, self.quantity, "PAYMENT_CONFIRMED", "Simple Payment"
        )

    def cancel_payment(self):
        messagebox.showinfo(
            "Payment Not Completed",
            "The payment was cancelled. No order was placed.",
            parent=self
        )
        self.destroy()


# ============================================================
# Local Transportation
# ============================================================

class TransportBookingWindow(Toplevel):
    """
    Local produce transportation booking between farmer (sender)
    and consumer (receiver).

    This is a local/demo estimator. Prices are configurable in
    TRANSPORT_OPTIONS and are not live quotes from transport providers.
    """

    TRANSPORT_OPTIONS = {
        "Tractor Trolley": {
            "rate": 18.0,
            "base": 250.0,
            "eta": "4-8 hours",
            "capacity": "Up to 2,500 kg"
        },
        "Mini Truck": {
            "rate": 25.0,
            "base": 300.0,
            "eta": "3-6 hours",
            "capacity": "Up to 1,500 kg"
        },
        "Pickup Van": {
            "rate": 20.0,
            "base": 220.0,
            "eta": "2-5 hours",
            "capacity": "Up to 1,000 kg"
        },
        "Small Tempo": {
            "rate": 22.0,
            "base": 250.0,
            "eta": "2-5 hours",
            "capacity": "Up to 1,200 kg"
        },
        "Delivery Auto": {
            "rate": 15.0,
            "base": 120.0,
            "eta": "1-3 hours",
            "capacity": "Up to 500 kg"
        },
        "E-Rickshaw": {
            "rate": 12.0,
            "base": 80.0,
            "eta": "1-3 hours",
            "capacity": "Up to 300 kg"
        }
    }

    def __init__(
        self,
        parent,
        controller,
        listing,
        quantity,
        transaction_id,
        payment_method,
        success_callback
    ):
        super().__init__(parent)

        self.controller = controller
        self.listing = listing
        self.quantity = quantity
        self.transaction_id = transaction_id
        self.payment_method = payment_method
        self.success_callback = success_callback

        self.title("AgroLink - Local Transport")
        self.geometry("570x650")
        self.resizable(False, False)
        self.configure(bg=Theme.CARD)
        self.transient(parent)
        self.grab_set()

        self.grid_columnconfigure(1, weight=1)

        Label(
            self,
            text="🚚 Local Transportation",
            font=Theme.H1,
            bg=Theme.CARD,
            fg=Theme.ORANGE
        ).grid(row=0, column=0, columnspan=2, pady=(18, 4))

        Label(
            self,
            text="Move farm produce directly from sender to receiver",
            font=Theme.NORMAL,
            bg=Theme.CARD,
            fg=Theme.MUTED
        ).grid(row=1, column=0, columnspan=2, pady=(0, 14))

        summary = (
            f'Produce: {listing["item"]} | '
            f'Quantity: {quantity:g} {listing["unit"]}\n'
            f'Sender: {listing["farmer"]} | '
            f'Receiver: {controller.current_user}'
        )
        Label(
            self,
            text=summary,
            font=Theme.SMALL,
            bg=Theme.LIGHT_GREEN,
            fg=Theme.DARK_GREEN,
            justify="left",
            anchor="w",
            padx=12,
            pady=10
        ).grid(row=2, column=0, columnspan=2, sticky="ew", padx=20, pady=8)

        Label(
            self,
            text="Sender / Pickup Address",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=3, column=0, sticky="w", padx=20, pady=7)

        self.pickup_entry = Entry(
            self, font=Theme.NORMAL, width=34, relief="solid", bd=1
        )
        self.pickup_entry.grid(
            row=3, column=1, padx=20, pady=7, ipady=4, sticky="ew"
        )

        Label(
            self,
            text="Receiver / Delivery Address",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=4, column=0, sticky="w", padx=20, pady=7)

        self.delivery_entry = Entry(
            self, font=Theme.NORMAL, width=34, relief="solid", bd=1
        )
        self.delivery_entry.grid(
            row=4, column=1, padx=20, pady=7, ipady=4, sticky="ew"
        )

        Label(
            self,
            text="Distance (km)",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=5, column=0, sticky="w", padx=20, pady=7)

        self.distance_entry = Entry(
            self, font=Theme.NORMAL, width=15, relief="solid", bd=1
        )
        self.distance_entry.insert(0, "10")
        self.distance_entry.grid(
            row=5, column=1, padx=20, pady=7, ipady=4, sticky="w"
        )
        self.distance_entry.bind("<KeyRelease>", self.update_estimate)

        Label(
            self,
            text="Transport Mode",
            font=Theme.NORMAL,
            bg=Theme.CARD
        ).grid(row=6, column=0, sticky="w", padx=20, pady=7)

        self.mode_var = StringVar(value="Pickup Van")
        self.mode_menu = OptionMenu(
            self,
            self.mode_var,
            *self.TRANSPORT_OPTIONS.keys(),
            command=lambda _value: self.update_estimate()
        )
        self.mode_menu.config(
            font=Theme.NORMAL,
            bg=Theme.WHITE,
            fg=Theme.TEXT,
            relief="solid",
            bd=1,
            width=22,
            highlightthickness=0
        )
        self.mode_menu.grid(
            row=6, column=1, padx=20, pady=7, sticky="w"
        )

        self.capacity_label = Label(
            self,
            text="",
            font=Theme.SMALL,
            bg=Theme.CARD,
            fg=Theme.MUTED
        )
        self.capacity_label.grid(
            row=7, column=0, columnspan=2, sticky="w", padx=20, pady=2
        )

        estimate_card = Frame(
            self, bg=Theme.LIGHT_GREEN,
            highlightbackground=Theme.BORDER,
            highlightthickness=1
        )
        estimate_card.grid(
            row=8, column=0, columnspan=2,
            sticky="ew", padx=20, pady=(14, 10)
        )

        self.estimate_label = Label(
            estimate_card,
            text="",
            font=Theme.H2,
            bg=Theme.LIGHT_GREEN,
            fg=Theme.DARK_GREEN,
            justify="left",
            anchor="w",
            padx=12,
            pady=10
        )
        self.estimate_label.grid(row=0, column=0, sticky="ew")

        Label(
            self,
            font=Theme.SMALL,
            bg=Theme.CARD,
            fg=Theme.MUTED
        ).grid(row=9, column=0, columnspan=2, pady=(0, 8))

        buttons = Frame(self, bg=Theme.CARD)
        buttons.grid(row=10, column=0, columnspan=2, pady=(2, 18))

        make_button(
            buttons,
            "Book Transport & Place Order",
            self.confirm_booking,
            bg=Theme.ORANGE,
            width=29
        ).grid(row=0, column=0, padx=6)

        Button(
            buttons,
            text="Cancel",
            command=self.destroy,
            font=Theme.BUTTON,
            bg=Theme.CARD,
            fg=Theme.RED,
            relief="flat",
            bd=0,
            cursor="hand2"
        ).grid(row=0, column=1, padx=6, ipadx=12, ipady=7)

        self.update_estimate()

    def update_estimate(self, event=None):
        mode = self.mode_var.get()
        details = self.TRANSPORT_OPTIONS[mode]

        try:
            distance = float(self.distance_entry.get().strip())
            if distance <= 0:
                raise ValueError
        except ValueError:
            self.estimate_label.config(
                text="Estimated Charge: Enter a valid distance."
            )
            self.capacity_label.config(
                text=f'Capacity: {details["capacity"]}'
            )
            return

        estimated_cost = details["base"] + details["rate"] * distance

        self.capacity_label.config(
            text=(
                f'Capacity: {details["capacity"]} | '
                f'Rate: ₹{details["rate"]:.0f}/km + '
                f'₹{details["base"]:.0f} base'
            )
        )
        self.estimate_label.config(
            text=(
                f'🚚 {mode}\n'
                f'Estimated Transport Charge: ₹{estimated_cost:.2f}\n'
                f'Estimated Delivery Time: {details["eta"]}'
            )
        )

    def confirm_booking(self):
        pickup = self.pickup_entry.get().strip()
        delivery = self.delivery_entry.get().strip()
        mode = self.mode_var.get()

        if not pickup or not delivery:
            messagebox.showwarning(
                "Addresses required",
                "Please enter both the sender/pickup and receiver/delivery "
                "addresses.",
                parent=self
            )
            return

        try:
            distance = float(self.distance_entry.get().strip())
            if distance <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid distance",
                "Enter a positive distance in kilometres.",
                parent=self
            )
            return

        details = self.TRANSPORT_OPTIONS[mode]
        estimated_cost = details["base"] + details["rate"] * distance

        transport = {
            "mode": mode,
            "pickup_address": pickup,
            "delivery_address": delivery,
            "distance_km": distance,
            "estimated_cost": estimated_cost,
            "eta": details["eta"],
            "capacity": details["capacity"],
            "status": "Booked"
        }

        if not messagebox.askyesno(
            "Confirm Local Transport",
            f'Book {mode} for {self.quantity:g} {self.listing["unit"]} '
            f'{self.listing["item"]}?\n\n'
            f'Distance: {distance:.1f} km\n'
            f'Estimated transport charge: ₹{estimated_cost:.2f}\n'
            f'ETA: {details["eta"]}\n\n'
            "The transport will be recorded with the order.",
            parent=self
        ):
            return

        self.destroy()
        self.success_callback(
            self.listing,
            self.quantity,
            self.transaction_id,
            self.payment_method,
            transport
        )


# ============================================================
# Consumer Dashboard
# ============================================================

class ConsumerDashboard(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller

        # Multiple listings can now be selected at once for a single
        # purchase run. Each row keeps its own checkbox (select_vars) and
        # its own quantity entry (qty_entries), keyed by row index.
        self.select_vars = {}
        self.qty_entries = {}
        self.purchase_queue = []

        self.navbar = NavBar(self, controller, "Consumer Marketplace")
        self.navbar.grid(row=0, column=0, sticky="ew")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        body = Frame(self, bg=Theme.BG)
        body.grid(row=1, column=0, sticky="nsew", padx=25, pady=20)
        body.grid_rowconfigure(2, weight=1)
        body.grid_columnconfigure(0, weight=1)

        Label(
            body,
            text="🛒 Consumer Marketplace",
            font=Theme.H1,
            bg=Theme.BG,
            fg=Theme.DARK_GREEN
        ).grid(row=0, column=0, sticky="w", pady=(0, 3))

        Label(
            body,
            text="Buy fresh produce directly from farmers",
            font=Theme.NORMAL,
            bg=Theme.BG,
            fg=Theme.MUTED
        ).grid(row=1, column=0, sticky="w", pady=(0, 12))

        # Main marketplace card
        card = make_card(body)
        card.grid(row=2, column=0, sticky="nsew")
        card.grid_rowconfigure(1, weight=1)
        card.grid_columnconfigure(0, weight=1)

        # Column headings
        header = Frame(card, bg=Theme.GREEN)
        header.grid(row=0, column=0, sticky="ew", padx=12, pady=(12, 0))

        # "Select" is its own narrow column so a checkbox lines up with each
        # row, and "Qty" lets every selected row carry its own quantity.
        headings = ["Select", "Produce", "Farmer", "Price / Unit", "Available", "Qty"]
        widths = [8, 20, 20, 16, 16, 10]

        for col in range(6):
            header.grid_columnconfigure(col, weight=1)
            Label(
                header,
                text=headings[col],
                font=Theme.H2,
                bg=Theme.GREEN,
                fg=Theme.WHITE,
                anchor="center",
                width=widths[col],
                pady=8
            ).grid(row=0, column=col, sticky="ew")

        # Rows are made with labels, so every value stays under its heading.
        self.rows_frame = Frame(card, bg=Theme.WHITE)
        self.rows_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=8)
        for col in range(6):
            self.rows_frame.grid_columnconfigure(col, weight=1)

        # Purchase controls
        bottom = Frame(card, bg=Theme.CARD)
        bottom.grid(row=2, column=0, sticky="ew", padx=12, pady=(2, 12))

        Label(
            bottom,
            text="Tick every product you want, set its quantity, then buy:",
            font=Theme.NORMAL,
            bg=Theme.CARD,
            fg=Theme.TEXT
        ).grid(row=0, column=0, columnspan=4, sticky="w", padx=5, pady=5)

        self.total_label = Label(
            bottom,
            text="Total: ₹0.00",
            font=Theme.H2,
            bg=Theme.CARD,
            fg=Theme.GREEN
        )
        self.total_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.pay_button = make_button(
            bottom,
            "Buy Selected ₹0.00",
            self.buy_selected,
            bg=Theme.GREEN,
            width=20
        )
        self.pay_button.grid(row=1, column=1, padx=8, pady=5)

        make_button(
            bottom,
            "Refresh",
            self.refresh,
            bg=Theme.BLUE,
            width=12
        ).grid(row=1, column=2, padx=5, pady=5)

        make_button(
            bottom,
            "Local Transport",
            self.open_transport_info,
            bg=Theme.ORANGE,
            width=18
        ).grid(row=1, column=3, padx=5, pady=5)

    def open_transport_info(self):
        messagebox.showinfo(
            "AgroLink Local Transport",
            "After payment, AgroLink lets you book local transportation "
            "from the farmer (sender) to you (receiver).\n\n"
            "Available modes include Tractor Trolley, Mini Truck, Pickup Van, "
            "Small Tempo, Delivery Auto and E-Rickshaw.\n\n"
            "Enter pickup and delivery addresses plus distance to get an "
            "estimated transport charge and ETA."
        )

    def on_show(self):
        self.navbar.set_user(self.controller.current_user, "Consumer")
        self.refresh()

    def refresh(self):
        self.select_vars = {}
        self.qty_entries = {}
        self.total_label.config(text="Total: ₹0.00")
        self.pay_button.config(text="Buy Selected ₹0.00")

        for widget in self.rows_frame.winfo_children():
            widget.destroy()

        listings = self.controller.market.produce_listings

        if not listings:
            Label(
                self.rows_frame,
                text="No produce is available right now.",
                font=Theme.NORMAL,
                bg=Theme.WHITE,
                fg=Theme.MUTED,
                pady=25
            ).grid(row=0, column=0, columnspan=6, sticky="ew")
            return

        for row, item in enumerate(listings):
            bg = Theme.LIGHT_GREEN if row % 2 == 0 else Theme.WHITE

            # A checkbox per row lets several products be picked at once.
            select_var = IntVar(value=0)
            self.select_vars[row] = select_var
            Checkbutton(
                self.rows_frame,
                variable=select_var,
                command=self.update_pay_button,
                bg=bg,
                activebackground=bg,
                highlightthickness=0,
                bd=0
            ).grid(row=row, column=0, padx=1, pady=1)

            values = [
                item["item"],
                item["farmer"],
                f'₹{item["price"]:.2f} / {item["unit"]}',
                f'{item["qty"]:g} {item["unit"]}'
            ]

            for offset, value in enumerate(values):
                Label(
                    self.rows_frame,
                    text=value,
                    font=Theme.NORMAL,
                    bg=bg,
                    fg=Theme.TEXT,
                    anchor="center",
                    pady=9
                ).grid(row=row, column=offset + 1, sticky="ew", padx=1, pady=1)

            # Every row carries its own quantity, so different products can
            # be bought in different amounts within the same purchase.
            qty_entry = Entry(
                self.rows_frame,
                width=8,
                font=Theme.NORMAL,
                relief="solid",
                bd=1,
                justify="center"
            )
            qty_entry.insert(0, "1")
            qty_entry.grid(row=row, column=5, padx=4, pady=3, ipady=3)
            qty_entry.bind("<KeyRelease>", self.update_pay_button)
            self.qty_entries[row] = qty_entry

    def update_pay_button(self, event=None):
        listings = self.controller.market.produce_listings
        total = 0.0

        for row, select_var in self.select_vars.items():
            if select_var.get() != 1:
                continue
            if row >= len(listings):
                continue

            try:
                qty = float(self.qty_entries[row].get().strip())
                if qty <= 0:
                    continue
            except ValueError:
                continue

            total += listings[row]["price"] * qty

        self.total_label.config(text=f"Total: ₹{total:.2f}")
        self.pay_button.config(text=f"Buy Selected ₹{total:.2f}")

    def buy_selected(self):
        listings = self.controller.market.produce_listings
        queue = []

        for row, select_var in self.select_vars.items():
            if select_var.get() != 1:
                continue

            if row >= len(listings):
                messagebox.showerror("Unavailable", "One of the listings is no longer available.")
                self.refresh()
                return

            try:
                buy_qty = float(self.qty_entries[row].get().strip())
                if buy_qty <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror(
                    "Invalid quantity",
                    f'Enter a valid positive quantity for {listings[row]["item"]}.'
                )
                return

            listing = listings[row]
            if buy_qty > listing["qty"]:
                messagebox.showerror(
                    "Not enough stock",
                    f'Only {listing["qty"]:g} {listing["unit"]} of '
                    f'{listing["item"]} is available.'
                )
                return

            queue.append((listing, buy_qty))

        if not queue:
            messagebox.showwarning(
                "Select produce",
                "Please tick at least one produce item first."
            )
            return

        # Items are paid for and shipped one at a time, reusing the same
        # single-item payment and transport flow for each queued item.
        self.purchase_queue = queue
        self.process_next_purchase()

    def process_next_purchase(self):
        if not self.purchase_queue:
            self.refresh()
            return

        listing, buy_qty = self.purchase_queue.pop(0)

        if listing not in self.controller.market.produce_listings:
            messagebox.showerror(
                "Unavailable",
                f'{listing["item"]} is no longer available. Skipping it.'
            )
            self.process_next_purchase()
            return

        if buy_qty > listing["qty"]:
            messagebox.showerror(
                "Not enough stock",
                f'Only {listing["qty"]:g} {listing["unit"]} of '
                f'{listing["item"]} is available now. Skipping it.'
            )
            self.process_next_purchase()
            return

        total = listing["price"] * buy_qty

        # Three simple payment steps: Pay -> Processing -> Success/Not completed.
        SimplePaymentWindow(
            self,
            self.controller,
            listing,
            buy_qty,
            total,
            self.payment_success
        )

    def payment_success(self, listing, buy_qty, transaction_id, method):
        # Payment is confirmed first. Before the final order is created,
        # collect sender -> receiver transport details.
        market = self.controller.market

        if listing not in market.produce_listings:
            messagebox.showerror(
                "Order failed",
                "This product is no longer available."
            )
            self.process_next_purchase()
            return

        TransportBookingWindow(
            self,
            self.controller,
            listing,
            buy_qty,
            transaction_id,
            method,
            self.complete_order_with_transport
        )

    def complete_order_with_transport(
        self,
        listing,
        buy_qty,
        transaction_id,
        method,
        transport
    ):
        market = self.controller.market

        if listing not in market.produce_listings:
            messagebox.showerror(
                "Order failed",
                "This product is no longer available."
            )
            self.process_next_purchase()
            return

        if buy_qty > listing["qty"]:
            messagebox.showerror(
                "Not enough stock",
                f'Only {listing["qty"]:g} {listing["unit"]} is available.'
            )
            self.process_next_purchase()
            return

        listing["qty"] -= buy_qty
        amount = listing["price"] * buy_qty

        order = {
            "id": market.new_order_id(),
            "consumer": self.controller.current_user,
            "farmer": listing["farmer"],
            "item": listing["item"],
            "qty": buy_qty,
            "unit": listing["unit"],
            "amount": amount,
            "transaction_id": transaction_id,
            "payment_method": method,
            "status": "Paid - Transport Booked",
            "transport": transport
        }

        market.orders.append(order)

        # Keep a separate transport record so the feature can later be
        # extended with driver assignment and live delivery tracking.
        transport_request = transport.copy()
        transport_request.update({
            "id": market.new_id(),
            "order_id": order["id"],
            "sender": listing["farmer"],
            "receiver": self.controller.current_user,
            "produce": listing["item"],
            "quantity": buy_qty,
            "unit": listing["unit"],
            "status": "Booked"
        })
        market.transport_requests.append(transport_request)

        # Save useful activity information inside the JSON user records too.
        consumer_data = market.users.get(self.controller.current_user)
        if consumer_data is not None:
            consumer_data.setdefault("activity", {
                "listed_products": [],
                "processing_requests": [],
                "orders": [],
                "total_sales": 0,
                "total_spent": 0
            })
            consumer_data["activity"]["orders"].append(order.copy())
            consumer_data["activity"]["total_spent"] += (
                amount + transport["estimated_cost"]
            )

        farmer_data = market.users.get(listing["farmer"])
        if farmer_data is not None:
            farmer_data.setdefault("activity", {
                "listed_products": [],
                "processing_requests": [],
                "orders": [],
                "total_sales": 0,
                "total_spent": 0
            })
            farmer_data["activity"]["total_sales"] += amount

        if listing["qty"] <= 0:
            market.produce_listings.remove(listing)

        market.save_data()

        messagebox.showinfo(
            "Order & Transport Booked",
            f'Order #{order["id"]} placed successfully!\\n\\n'
            f'Product: {order["item"]}\\n'
            f'Quantity: {order["qty"]:g} {order["unit"]}\\n'
            f'Produce Amount: ₹{order["amount"]:.2f}\\n'
            f'Payment: {method}\\n\\n'
            f'Sender: {order["farmer"]}\\n'
            f'Receiver: {order["consumer"]}\\n'
            f'Transport: {transport["mode"]}\\n'
            f'Distance: {transport["distance_km"]:.1f} km\\n'
            f'Estimated Transport: ₹{transport["estimated_cost"]:.2f}\\n'
            f'Estimated Delivery: {transport["eta"]}\\n\\n'
            "Transport status: BOOKED"
        )

        # Move on to the next queued item, if any were also selected.
        self.process_next_purchase()


# ============================================================
# Processor Dashboard
# ============================================================

class ProcessorDashboard(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=Theme.BG)
        self.controller = controller

        # Several crop requests can be picked at once, one checkbox per row.
        self.select_vars = {}

        self.navbar = NavBar(self, controller, "Factory Processor Dashboard")
        self.navbar.grid(row=0, column=0, sticky="ew")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        body = Frame(self, bg=Theme.BG)
        body.grid(row=1, column=0, sticky="nsew", padx=20, pady=18)
        body.grid_rowconfigure(1, weight=1)
        body.grid_columnconfigure(0, weight=1)

        Label(
            body,
            text="🏭 Incoming Commodity Crops",
            font=Theme.H1,
            bg=Theme.BG,
            fg=Theme.ORANGE
        ).grid(row=0, column=0, sticky="w", pady=(0, 12))

        card = make_card(body)
        card.grid(row=1, column=0, sticky="nsew", ipadx=10, ipady=10)
        card.grid_rowconfigure(1, weight=1)
        card.grid_columnconfigure(0, weight=1)

        Label(
            card,
            text="Farmer Processing Requests",
            font=Theme.H2,
            bg=Theme.CARD,
            fg=Theme.ORANGE
        ).grid(row=0, column=0, sticky="w", padx=14, pady=(10, 3))

        self.request_rows = Frame(card, bg=Theme.WHITE)
        self.request_rows.grid(row=1, column=0, sticky="nsew", padx=12, pady=8)

        for col in range(7):
            self.request_rows.grid_columnconfigure(col, weight=1)

        headings = [
            "Select", "Crop", "Farmer", "Quantity", "Processing",
            "MSP / kg", "Expected / kg"
        ]
        for col, heading in enumerate(headings):
            Label(
                self.request_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.ORANGE,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        self.process_button = make_button(
            card, "Process Selected Crops",
            self.process_selected, bg=Theme.ORANGE, width=24
        )
        self.process_button.grid(
            row=2, column=0, padx=14, pady=(2, 12), sticky="w"
        )

    def on_show(self):
        self.navbar.set_user(self.controller.current_user, "Processor")
        self.refresh()

    def refresh(self):
        self.select_vars = {}
        self.process_button.config(text="Process Selected Crops")

        for widget in self.request_rows.winfo_children():
            widget.destroy()

        headings = [
            "Select", "Crop", "Farmer", "Quantity", "Processing",
            "MSP / kg", "Expected / kg"
        ]
        for col, heading in enumerate(headings):
            Label(
                self.request_rows,
                text=heading,
                font=Theme.SMALL,
                bg=Theme.ORANGE,
                fg=Theme.WHITE,
                anchor="center",
                pady=7
            ).grid(row=0, column=col, sticky="ew", padx=1, pady=1)

        requests = self.controller.market.incoming_crops

        if not requests:
            Label(
                self.request_rows,
                text="No farmer processing requests are waiting.",
                font=Theme.NORMAL,
                bg=Theme.WHITE,
                fg=Theme.MUTED,
                pady=18
            ).grid(row=1, column=0, columnspan=7, sticky="ew")
            return

        for row, req in enumerate(requests, start=1):
            bg = Theme.LIGHT_GREEN if row % 2 else Theme.WHITE
            msp = self.controller.market.get_msp(req["crop"])
            expected = req.get("expected_price")

            # A checkbox per row lets several crop requests be accepted
            # for processing in one go.
            select_var = IntVar(value=0)
            self.select_vars[row - 1] = select_var
            Checkbutton(
                self.request_rows,
                variable=select_var,
                command=self.update_process_button,
                bg=bg,
                activebackground=bg,
                highlightthickness=0,
                bd=0
            ).grid(row=row, column=0, padx=1, pady=1)

            values = [
                req["crop"],
                req["farmer"],
                f'{req["qty"]:g} {req["unit"]}',
                req["goal"],
                f'₹{msp:.2f}' if msp is not None else "—",
                f'₹{expected:.2f}' if expected is not None else "—"
            ]

            for offset, value in enumerate(values):
                Label(
                    self.request_rows,
                    text=value,
                    font=Theme.SMALL,
                    bg=bg,
                    fg=Theme.TEXT,
                    anchor="center",
                    wraplength=130,
                    pady=7
                ).grid(row=row, column=offset + 1, sticky="ew", padx=1, pady=1)

    def update_process_button(self):
        count = sum(1 for var in self.select_vars.values() if var.get() == 1)
        if count == 0:
            self.process_button.config(text="Process Selected Crops")
        elif count == 1:
            self.process_button.config(text="Process 1 Selected Crop")
        else:
            self.process_button.config(text=f"Process {count} Selected Crops")

    def process_selected(self):
        market = self.controller.market
        requests = market.incoming_crops

        selected_requests = [
            requests[index]
            for index, var in self.select_vars.items()
            if var.get() == 1 and index < len(requests)
        ]

        if not selected_requests:
            messagebox.showwarning(
                "Select crop",
                "Please tick at least one crop request first."
            )
            return

        accepted_summary = []
        for req in selected_requests:
            if req in market.incoming_crops:
                market.incoming_crops.remove(req)
                accepted_summary.append(f'{req["crop"]} from {req["farmer"]}')

        market.save_data()

        if accepted_summary:
            messagebox.showinfo(
                "Processing started",
                "The following requests have been accepted for processing:\n\n"
                + "\n".join(accepted_summary)
            )
        else:
            messagebox.showerror(
                "Unavailable",
                "The selected requests are no longer available."
            )

        self.refresh()



if __name__ == "__main__":
    app = AgroLinkApp()
    app.mainloop()
