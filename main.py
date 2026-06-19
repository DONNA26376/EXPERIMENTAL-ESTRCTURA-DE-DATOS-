import customtkinter as ctk

from config import COLOR_SIDEBAR
from database import crear_tablas

from views.dashboard import DashboardFrame
from views.pacientes import PacientesFrame
from views.medicos import MedicosFrame
from views.turnos import TurnosFrame
from views.reportes import ReportesFrame


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configuración ventana
        self.title("🏥 MediTurno")
        self.geometry("1200x700")
        self.minsize(1000, 600)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        crear_tablas()

        self.frame_actual = None

        # Layout principal
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.crear_sidebar()
        self.crear_contenedor()

        # Pantalla inicial
        self.mostrar_frame(DashboardFrame)

    def crear_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            fg_color="#1E293B",
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.sidebar.grid_propagate(False)

        # Logo/Título
        titulo = ctk.CTkLabel(
            self.sidebar,
            text="🏥 MediTurno",
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        )

        titulo.pack(pady=(30, 10))

        subtitulo = ctk.CTkLabel(
            self.sidebar,
            text="MENÚ PRINCIPAL",
            font=("Segoe UI", 14),
            text_color="#CBD5E1"
        )

        subtitulo.pack(pady=(0, 20))

        botones = [
            ("🏠 Inicio", DashboardFrame),
            ("👤 Pacientes", PacientesFrame),
            ("🩺 Médicos", MedicosFrame),
            ("📅 Turnos", TurnosFrame),
            ("📊 Reportes", ReportesFrame)
        ]

        for texto, frame in botones:

            boton = ctk.CTkButton(
                self.sidebar,
                text=texto,
                height=45,
                corner_radius=12,
                font=("Segoe UI", 14),
                fg_color="#3B82F6",
                hover_color="#2563EB",
                command=lambda f=frame: self.mostrar_frame(f)
            )

            boton.pack(
                fill="x",
                padx=15,
                pady=8
            )

        # Pie de menú
        footer = ctk.CTkLabel(
            self.sidebar,
            text="Versión 1.0",
            font=("Segoe UI", 12),
            text_color="#94A3B8"
        )

        footer.pack(side="bottom", pady=15)

    def crear_contenedor(self):

        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.container.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def mostrar_frame(self, frame_class):

        if self.frame_actual:
            self.frame_actual.destroy()

        self.frame_actual = frame_class(self.container)

        self.frame_actual.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.frame_actual.tkraise()


if __name__ == "__main__":
    app = App()
    app.mainloop()