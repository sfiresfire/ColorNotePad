#!/usr/bin/env python3

import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser
import json
import os


class ColorNotepad:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x700")
        self.root.minsize(700, 500)

        self.file_path = None

        # ------------------------------------------
        # THEMES
        # ------------------------------------------

        self.themes = {
            "light": {
                "bg": "#ffffff",
                "fg": "#000000",
                "toolbar": "#eeeeee",
                "button": "#dddddd",
                "button_fg": "#000000",
                "select_bg": "#3399ff",
                "select_fg": "#ffffff",
                "status": "#eeeeee"
            },

            "dark": {
                "bg": "#1e1e1e",
                "fg": "#eeeeee",
                "toolbar": "#252526",
                "button": "#3a3a3a",
                "button_fg": "#ffffff",
                "select_bg": "#264f78",
                "select_fg": "#ffffff",
                "status": "#252526"
            }
        }

        self.current_theme = "light"

        # ------------------------------------------
        # CREATE GUI
        # ------------------------------------------

        self.create_toolbar()
        self.create_text_area()
        self.create_menu()
        self.create_status_bar()

        self.apply_theme()

        # ------------------------------------------
        # KEYBOARD SHORTCUTS
        # ------------------------------------------

        self.root.bind(
            "<Control-n>",
            lambda event: self.new_file()
        )

        self.root.bind(
            "<Control-o>",
            lambda event: self.open_file()
        )

        self.root.bind(
            "<Control-s>",
            lambda event: self.save_file()
        )

        self.root.bind(
            "<Control-Shift-S>",
            lambda event: self.save_as()
        )

        self.root.bind(
            "<Control-f>",
            lambda event: self.find_text()
        )

        self.root.bind(
            "<F5>",
            lambda event: self.toggle_theme()
        )

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.exit_app
        )

        self.update_title()

    # ==================================================
    # TEXT AREA
    # ==================================================

    def create_text_area(self):

        frame = tk.Frame(self.root)

        frame.pack(
            fill="both",
            expand=True
        )

        self.text = tk.Text(
            frame,
            wrap="word",
            undo=True,
            font=("Arial", 14),
            padx=10,
            pady=10
        )

        scrollbar = tk.Scrollbar(
            frame,
            command=self.text.yview
        )

        self.text.configure(
            yscrollcommand=scrollbar.set
        )

        self.text.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    # ==================================================
    # TOOLBAR
    # ==================================================

    def create_toolbar(self):

        self.toolbar = tk.Frame(
            self.root,
            height=45
        )

        self.toolbar.pack(
            side="top",
            fill="x"
        )

        self.buttons = []

        # Bold
        self.bold_button = tk.Button(
            self.toolbar,
            text="B",
            font=("Arial", 12, "bold"),
            width=3,
            command=self.toggle_bold
        )

        self.bold_button.pack(
            side="left",
            padx=2,
            pady=5
        )

        self.buttons.append(self.bold_button)

        # Italic
        self.italic_button = tk.Button(
            self.toolbar,
            text="I",
            font=("Arial", 12, "italic"),
            width=3,
            command=self.toggle_italic
        )

        self.italic_button.pack(
            side="left",
            padx=2,
            pady=5
        )

        self.buttons.append(self.italic_button)

        # Underline
        self.underline_button = tk.Button(
            self.toolbar,
            text="U",
            font=("Arial", 12, "underline"),
            width=3,
            command=self.toggle_underline
        )

        self.underline_button.pack(
            side="left",
            padx=2,
            pady=5
        )

        self.buttons.append(self.underline_button)

        # Text color
        self.color_button = tk.Button(
            self.toolbar,
            text="Text Color",
            command=self.choose_color
        )

        self.color_button.pack(
            side="left",
            padx=5,
            pady=5
        )

        self.buttons.append(self.color_button)

        # Clear formatting
        self.clear_button = tk.Button(
            self.toolbar,
            text="Clear Format",
            command=self.clear_format
        )

        self.clear_button.pack(
            side="left",
            padx=5,
            pady=5
        )

        self.buttons.append(self.clear_button)

        # Font size
        self.size_label = tk.Label(
            self.toolbar,
            text=" Size:"
        )

        self.size_label.pack(
            side="left"
        )

        self.size_box = tk.Spinbox(
            self.toolbar,
            from_=6,
            to=72,
            width=5,
            command=self.change_size
        )

        self.size_box.delete(
            0,
            tk.END
        )

        self.size_box.insert(
            0,
            "14"
        )

        self.size_box.pack(
            side="left",
            padx=5
        )

        self.size_button = tk.Button(
            self.toolbar,
            text="Apply Size",
            command=self.change_size
        )

        self.size_button.pack(
            side="left",
            padx=2
        )

        self.buttons.append(self.size_button)

        # Theme button
        self.theme_button = tk.Button(
            self.toolbar,
            text="🌙 Dark Mode",
            command=self.toggle_theme
        )

        self.theme_button.pack(
            side="right",
            padx=8,
            pady=5
        )

        self.buttons.append(self.theme_button)

    # ==================================================
    # MENU
    # ==================================================

    def create_menu(self):

        self.menu_bar = tk.Menu(
            self.root
        )

        # FILE
        self.file_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        self.file_menu.add_command(
            label="New",
            accelerator="Ctrl+N",
            command=self.new_file
        )

        self.file_menu.add_command(
            label="Open",
            accelerator="Ctrl+O",
            command=self.open_file
        )

        self.file_menu.add_command(
            label="Save",
            accelerator="Ctrl+S",
            command=self.save_file
        )

        self.file_menu.add_command(
            label="Save As",
            accelerator="Ctrl+Shift+S",
            command=self.save_as
        )

        self.file_menu.add_separator()

        self.file_menu.add_command(
            label="Exit",
            command=self.exit_app
        )

        self.menu_bar.add_cascade(
            label="File",
            menu=self.file_menu
        )

        # EDIT
        self.edit_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        self.edit_menu.add_command(
            label="Undo",
            command=lambda: self.text.edit_undo()
        )

        self.edit_menu.add_command(
            label="Redo",
            command=lambda: self.text.edit_redo()
        )

        self.edit_menu.add_separator()

        self.edit_menu.add_command(
            label="Cut",
            command=lambda: self.text.event_generate(
                "<<Cut>>"
            )
        )

        self.edit_menu.add_command(
            label="Copy",
            command=lambda: self.text.event_generate(
                "<<Copy>>"
            )
        )

        self.edit_menu.add_command(
            label="Paste",
            command=lambda: self.text.event_generate(
                "<<Paste>>"
            )
        )

        self.edit_menu.add_separator()

        self.edit_menu.add_command(
            label="Select All",
            command=self.select_all
        )

        self.edit_menu.add_command(
            label="Find",
            accelerator="Ctrl+F",
            command=self.find_text
        )

        self.menu_bar.add_cascade(
            label="Edit",
            menu=self.edit_menu
        )

        # FORMAT
        self.format_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        self.format_menu.add_command(
            label="Text Color",
            command=self.choose_color
        )

        self.format_menu.add_command(
            label="Bold",
            command=self.toggle_bold
        )

        self.format_menu.add_command(
            label="Italic",
            command=self.toggle_italic
        )

        self.format_menu.add_command(
            label="Underline",
            command=self.toggle_underline
        )

        self.format_menu.add_command(
            label="Clear Formatting",
            command=self.clear_format
        )

        self.menu_bar.add_cascade(
            label="Format",
            menu=self.format_menu
        )

        # VIEW
        self.view_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        self.view_menu.add_command(
            label="Light Mode",
            command=lambda: self.set_theme("light")
        )

        self.view_menu.add_command(
            label="Dark Mode",
            command=lambda: self.set_theme("dark")
        )

        self.view_menu.add_separator()

        self.view_menu.add_command(
            label="Toggle Theme",
            accelerator="F5",
            command=self.toggle_theme
        )

        self.menu_bar.add_cascade(
            label="View",
            menu=self.view_menu
        )

        # HELP
        self.help_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        self.help_menu.add_command(
            label="About",
            command=self.about
        )

        self.menu_bar.add_cascade(
            label="Help",
            menu=self.help_menu
        )

        self.root.config(
            menu=self.menu_bar
        )

    # ==================================================
    # STATUS BAR
    # ==================================================

    def create_status_bar(self):

        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            anchor="w",
            padx=10
        )

        self.status_bar.pack(
            side="bottom",
            fill="x"
        )

    # ==================================================
    # THEME
    # ==================================================

    def set_theme(self, theme):

        if theme not in self.themes:
            return

        self.current_theme = theme

        self.apply_theme()

    def toggle_theme(self):

        if self.current_theme == "light":
            self.set_theme("dark")
        else:
            self.set_theme("light")

    def apply_theme(self):

        theme = self.themes[
            self.current_theme
        ]

        self.root.configure(
            bg=theme["bg"]
        )

        self.toolbar.configure(
            bg=theme["toolbar"]
        )

        self.text.configure(
            bg=theme["bg"],
            fg=theme["fg"],
            insertbackground=theme["fg"],
            selectbackground=theme["select_bg"],
            selectforeground=theme["select_fg"]
        )

        self.status_bar.configure(
            bg=theme["status"],
            fg=theme["fg"]
        )

        for button in self.buttons:

            button.configure(
                bg=theme["button"],
                fg=theme["button_fg"],
                activebackground=theme["select_bg"],
                activeforeground=theme["select_fg"]
            )

        self.size_label.configure(
            bg=theme["toolbar"],
            fg=theme["fg"]
        )

        self.size_box.configure(
            bg=theme["button"],
            fg=theme["button_fg"],
            insertbackground=theme["button_fg"],
            buttonbackground=theme["button"]
        )

        if self.current_theme == "dark":

            self.theme_button.configure(
                text="☀️ Light Mode"
            )

        else:

            self.theme_button.configure(
                text="🌙 Dark Mode"
            )

        self.update_status()

    # ==================================================
    # COLOR
    # ==================================================

    def choose_color(self):

        try:

            start = self.text.index(
                "sel.first"
            )

            end = self.text.index(
                "sel.last"
            )

        except tk.TclError:

            messagebox.showinfo(
                "Select Text",
                "Select some text first."
            )

            return

        color = colorchooser.askcolor(
            title="Choose Text Color"
        )

        if not color or not color[1]:
            return

        hex_color = color[1]

        tag_name = (
            "color_" +
            hex_color.replace(
                "#",
                ""
            )
        )

        self.text.tag_configure(
            tag_name,
            foreground=hex_color
        )

        self.text.tag_add(
            tag_name,
            start,
            end
        )

    # ==================================================
    # BOLD
    # ==================================================

    def toggle_bold(self):

        self.apply_format(
            "bold",
            font=("Arial", 14, "bold")
        )

    # ==================================================
    # ITALIC
    # ==================================================

    def toggle_italic(self):

        self.apply_format(
            "italic",
            font=("Arial", 14, "italic")
        )

    # ==================================================
    # UNDERLINE
    # ==================================================

    def toggle_underline(self):

        self.apply_format(
            "underline",
            font=("Arial", 14, "underline")
        )

    # ==================================================
    # FORMAT HELPER
    # ==================================================

    def apply_format(self, tag, **options):

        try:

            start = self.text.index(
                "sel.first"
            )

            end = self.text.index(
                "sel.last"
            )

        except tk.TclError:

            messagebox.showinfo(
                "Select Text",
                "Select some text first."
            )

            return

        self.text.tag_configure(
            tag,
            **options
        )

        if self.has_tag_in_range(
            tag,
            start,
            end
        ):

            self.text.tag_remove(
                tag,
                start,
                end
            )

        else:

            self.text.tag_add(
                tag,
                start,
                end
            )

    # ==================================================
    # FONT SIZE
    # ==================================================

    def change_size(self):

        try:

            size = int(
                self.size_box.get()
            )

        except ValueError:

            return

        try:

            start = self.text.index(
                "sel.first"
            )

            end = self.text.index(
                "sel.last"
            )

        except tk.TclError:

            messagebox.showinfo(
                "Select Text",
                "Select some text first."
            )

            return

        tag = f"size_{size}"

        self.text.tag_configure(
            tag,
            font=("Arial", size)
        )

        self.text.tag_add(
            tag,
            start,
            end
        )

    # ==================================================
    # CLEAR FORMATTING
    # ==================================================

    def clear_format(self):

        try:

            start = self.text.index(
                "sel.first"
            )

            end = self.text.index(
                "sel.last"
            )

        except tk.TclError:

            messagebox.showinfo(
                "Select Text",
                "Select some text first."
            )

            return

        for tag in self.text.tag_names():

            self.text.tag_remove(
                tag,
                start,
                end
            )

    # ==================================================
    # CHECK TAG
    # ==================================================

    def has_tag_in_range(
        self,
        tag,
        start,
        end
    ):

        ranges = self.text.tag_ranges(
            tag
        )

        for i in range(
            0,
            len(ranges),
            2
        ):

            tag_start = ranges[i]
            tag_end = ranges[i + 1]

            if (
                self.text.compare(
                    tag_start,
                    "<",
                    end
                )
                and
                self.text.compare(
                    tag_end,
                    ">",
                    start
                )
            ):

                return True

        return False

    # ==================================================
    # NEW
    # ==================================================

    def new_file(self):

        self.text.delete(
            "1.0",
            tk.END
        )

        self.file_path = None

        self.update_title()

    # ==================================================
    # OPEN
    # ==================================================

    def open_file(self):

        path = filedialog.askopenfilename(
            title="Open File",
            filetypes=[
                (
                    "Color Notepad",
                    "*.rnote"
                ),
                (
                    "Text files",
                    "*.txt"
                ),
                (
                    "All files",
                    "*.*"
                )
            ]
        )

        if not path:
            return

        try:

            self.text.delete(
                "1.0",
                tk.END
            )

            if path.endswith(
                ".rnote"
            ):

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    data = json.load(
                        file
                    )

                self.text.insert(
                    "1.0",
                    data.get(
                        "text",
                        ""
                    )
                )

                for item in data.get(
                    "formats",
                    []
                ):

                    tag = item["tag"]
                    tag_type = item["type"]
                    value = item["value"]

                    if tag_type == "color":

                        self.text.tag_configure(
                            tag,
                            foreground=value
                        )

                    elif tag_type == "size":

                        self.text.tag_configure(
                            tag,
                            font=(
                                "Arial",
                                int(value)
                            )
                        )

                    elif tag_type == "bold":

                        self.text.tag_configure(
                            tag,
                            font=(
                                "Arial",
                                14,
                                "bold"
                            )
                        )

                    elif tag_type == "italic":

                        self.text.tag_configure(
                            tag,
                            font=(
                                "Arial",
                                14,
                                "italic"
                            )
                        )

                    elif tag_type == "underline":

                        self.text.tag_configure(
                            tag,
                            font=(
                                "Arial",
                                14,
                                "underline"
                            )
                        )

                    self.text.tag_add(
                        tag,
                        item["start"],
                        item["end"]
                    )

            else:

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    content = file.read()

                self.text.insert(
                    "1.0",
                    content
                )

            self.file_path = path

            self.update_title()

        except Exception as error:

            messagebox.showerror(
                "Open Error",
                str(error)
            )

    # ==================================================
    # SAVE
    # ==================================================

    def save_file(self):

        if not self.file_path:

            return self.save_as()

        try:

            if self.file_path.lower().endswith(".txt"):

                content = self.text.get(
                    "1.0",
                    "end-1c"
                )

                with open(
                    self.file_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(content)

            else:

                # Save as the rich .rnote format.
                if not self.file_path.lower().endswith(".rnote"):
                    self.file_path += ".rnote"

                self.save_rich_file(
                    self.file_path
                )

            self.update_title()

            return True

        except Exception as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

            return False

    # ==================================================
    # SAVE AS
    # ==================================================

    def save_as(self):

        path = filedialog.asksaveasfilename(
            title="Save File",
            defaultextension=".rnote",
            filetypes=[
                (
                    "Color Notepad",
                    "*.rnote"
                ),
                (
                    "Text files",
                    "*.txt"
                ),
                (
                    "All files",
                    "*.*"
                )
            ]
        )

        if not path:
            return False

        # Only add .rnote when the user did not choose an extension.
        # If they choose .txt, keep it as a normal text file.
        root_name, extension = os.path.splitext(path)

        if not extension:
            path = path + ".rnote"

        elif extension.lower() not in (".rnote", ".txt"):
            path = path + ".rnote"

        self.file_path = path

        return self.save_file()

    # ==================================================
    # SAVE RICH TEXT
    # ==================================================

    def save_rich_file(
        self,
        path
    ):

        content = self.text.get(
            "1.0",
            "end-1c"
        )

        formats = []

        for tag in self.text.tag_names():

            ranges = self.text.tag_ranges(
                tag
            )

            if not ranges:
                continue

            if tag.startswith(
                "color_"
            ):

                tag_type = "color"

                value = self.text.tag_cget(
                    tag,
                    "foreground"
                )

            elif tag.startswith(
                "size_"
            ):

                tag_type = "size"

                value = tag.replace(
                    "size_",
                    ""
                )

            elif tag == "bold":

                tag_type = "bold"
                value = True

            elif tag == "italic":

                tag_type = "italic"
                value = True

            elif tag == "underline":

                tag_type = "underline"
                value = True

            else:

                continue

            for i in range(
                0,
                len(ranges),
                2
            ):

                formats.append(
                    {
                        "tag": tag,
                        "type": tag_type,
                        "value": value,
                        "start": str(
                            ranges[i]
                        ),
                        "end": str(
                            ranges[i + 1]
                        )
                    }
                )

        data = {
            "text": content,
            "formats": formats
        }

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=2
            )

    # ==================================================
    # SELECT ALL
    # ==================================================

    def select_all(self):

        self.text.tag_add(
            "sel",
            "1.0",
            tk.END
        )

    # ==================================================
    # FIND
    # ==================================================

    def find_text(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Find"
        )

        window.geometry(
            "400x100"
        )

        tk.Label(
            window,
            text="Find:"
        ).pack(
            side="left",
            padx=10
        )

        entry = tk.Entry(
            window,
            width=30
        )

        entry.pack(
            side="left"
        )

        entry.focus()

        def search():

            self.text.tag_remove(
                "found",
                "1.0",
                tk.END
            )

            query = entry.get()

            if not query:
                return

            start = "1.0"

            while True:

                position = self.text.search(
                    query,
                    start,
                    stopindex=tk.END
                )

                if not position:
                    break

                end = (
                    f"{position}+"
                    f"{len(query)}c"
                )

                self.text.tag_add(
                    "found",
                    position,
                    end
                )

                start = end

            self.text.tag_configure(
                "found",
                background="yellow",
                foreground="black"
            )

        tk.Button(
            window,
            text="Find",
            command=search
        ).pack(
            side="left",
            padx=5
        )

        entry.bind(
            "<Return>",
            lambda event: search()
        )

    # ==================================================
    # TITLE
    # ==================================================

    def update_title(self):

        if self.file_path:

            filename = os.path.basename(
                self.file_path
            )

            self.root.title(
                f"Color Notepad - {filename}"
            )

        else:

            self.root.title(
                "Color Notepad - Untitled"
            )

        self.update_status()

    # ==================================================
    # STATUS
    # ==================================================

    def update_status(self):

        mode = (
            "Light Mode"
            if self.current_theme == "light"
            else "Dark Mode"
        )

        self.status_bar.configure(
            text=f"Ready    |    {mode}"
        )

    # ==================================================
    # ABOUT
    # ==================================================

    def about(self):

        messagebox.showinfo(
            "About Rich Notepad",
            "Color Notepad\n\n"
            "A Python rich-text editor with "
            "Light and Dark Mode."
        )

    # ==================================================
    # EXIT
    # ==================================================

    def exit_app(self):

        self.root.destroy()


# ======================================================
# START
# ======================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ColorNotepad(
        root
    )

    root.mainloop()
