import tkinter as tk
from tkinter import ttk, messagebox

from course import Course


class App:
    def __init__(self, root):
        self.root = root
        self.course = Course("Python негіздері", 2)

        root.title("Курсқа тіркелу жүйесі (12-нұсқа)")
        root.geometry("640x500")
        root.minsize(560, 420)

        main = ttk.Frame(root, padding=15)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(3, weight=1)

        # Курс параметрлері
        box = ttk.LabelFrame(main, text="Курс", padding=10)
        box.grid(row=0, column=0, sticky="ew")
        box.columnconfigure(1, weight=1)
        ttk.Label(box, text="Атауы:").grid(row=0, column=0)
        self.title_entry = ttk.Entry(box)
        self.title_entry.insert(0, self.course.title)
        self.title_entry.grid(row=0, column=1, sticky="ew", padx=5)
        ttk.Label(box, text="Орын саны:").grid(row=0, column=2)
        self.seats_entry = ttk.Entry(box, width=6)
        self.seats_entry.insert(0, str(self.course.seats))
        self.seats_entry.grid(row=0, column=3, padx=5)
        ttk.Button(box, text="Курс құру", command=self.create).grid(row=0, column=4)

        # Студент
        box = ttk.LabelFrame(main, text="Студент", padding=10)
        box.grid(row=1, column=0, sticky="ew", pady=10)
        box.columnconfigure(0, weight=1)
        self.name_entry = ttk.Entry(box)
        self.name_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        self.name_entry.bind("<Return>", lambda event: self.enroll())
        ttk.Button(box, text="Тіркеу", command=self.enroll).grid(row=0, column=1)
        ttk.Button(box, text="Бас тарту", command=self.cancel).grid(row=0, column=2, padx=(5, 0))

        self.info = ttk.Label(main, font=("Segoe UI", 11, "bold"))
        self.info.grid(row=2, column=0, sticky="w")

        # Тізім
        self.table = ttk.Treeview(main, columns=("n", "name"), show="headings")
        self.table.heading("n", text="№")
        self.table.heading("name", text="Студенттің аты-жөні")
        self.table.column("n", width=50, stretch=False, anchor="center")
        self.table.grid(row=3, column=0, sticky="nsew", pady=5)
        self.table.bind("<<TreeviewSelect>>", self.select)

        self.status = ttk.Label(main, text="Студенттің атын енгізіңіз.")
        self.status.grid(row=4, column=0, sticky="w")

        self.refresh()
        self.name_entry.focus()

    def create(self):
        title = self.title_entry.get().strip()
        try:
            seats = int(self.seats_entry.get())
        except ValueError:
            seats = 0
        if not title or seats < 1:
            messagebox.showerror("Қате", "Курс атауын және оң орын санын енгізіңіз.")
            return
        if self.course.students and not messagebox.askyesno(
                "Растау", "Қазіргі тізім өшіріледі. Жалғастыру керек пе?"):
            return
        self.course = Course(title, seats)
        self.refresh()
        self.show("Жаңа курс құрылды.")

    def enroll(self):
        name = self.name_entry.get().strip()
        if not name:
            self.show("Студенттің атын енгізіңіз.", "red")
        elif self.course.enroll(name):
            self.name_entry.delete(0, "end")
            self.refresh()
            self.show(f"{name} тіркелді.", "green")
        elif name in self.course.students:
            self.show(f"{name} бұрыннан тіркелген.", "red")
        else:
            self.show("Бос орын жоқ.", "red")

    def cancel(self):
        name = self.name_entry.get().strip()
        if self.course.cancel(name):
            self.name_entry.delete(0, "end")
            self.refresh()
            self.show(f"{name} тіркеуден шығарылды.", "green")
        else:
            self.show("Мұндай студент тізімде жоқ.", "red")

    def select(self, event):
        selected = self.table.selection()
        if selected:
            index = self.table.index(selected[0])
            self.name_entry.delete(0, "end")
            self.name_entry.insert(0, self.course.students[index])

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for number, name in enumerate(self.course.students, 1):
            self.table.insert("", "end", values=(number, name))
        free = self.course.seats - len(self.course.students)
        self.info.config(
            text=f"{self.course.title}: бос орын {free} / {self.course.seats}")

    def show(self, text, color="black"):
        self.status.config(text=text, foreground=color)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()