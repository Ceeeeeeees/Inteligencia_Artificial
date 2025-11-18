import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import time
from class_Map import Board
from class_Agent import Human, Octopus
from class_Astar import AStar

class AgentSimulatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Agentes Inteligentes - A*")
        self.root.geometry("1400x800")
        self.root.configure(bg='#2c3e50')

        # Variables de control
        self.running = False
        self.paused = False
        self.current_step = 0
        self.speed = 200  # milisegundos entre pasos

        # Coordenadas de los elementos
        self.TEMPLE = (10, 2)
        self.KEY = (7, 13)
        self.PORTAL = (10, 9)
        self.HUMAN_START = (7, 2)
        self.OCTOPUS_START = (13, 11)

        # Archivo del mapa
        self.archivo_tablero = "./board1.txt"

        # Variables de paths
        self.path_index_HK = 0
        self.path_index_HKT = 0
        self.path_index_HKTP = 0
        self.path_index_OK = 0
        self.path_index_OKT = 0
        self.path_index_OKTP = 0

        self.flag_HK = True
        self.flag_HKT = True
        self.flag_HKTP = True
        self.flag_OK = True
        self.flag_OKT = True
        self.flag_OKTP = True

        # Inicializar componentes
        self.initialize_game()
        self.create_widgets()
        self.load_images()

    def initialize_game(self):
        """Inicializa los mapas y agentes"""
        self.mapaH = Board(self.archivo_tablero, self.HUMAN_START, self.KEY, self.PORTAL, self.TEMPLE)
        self.mapaO = Board(self.archivo_tablero, self.OCTOPUS_START, self.KEY, self.PORTAL, self.TEMPLE)

        self.agent_human = Human(self.mapaH)
        self.agent_octopus = Octopus(self.mapaO)

        # Crear instancias de A*
        self.astarHumanKey = AStar(self.mapaH, self.agent_human, "Human_Key")
        self.astarHumanKeyTemple = AStar(self.mapaH, self.agent_human, "Human_Key_Temple")
        self.astarHumanKeyTemplePortal = AStar(self.mapaH, self.agent_human, "Human_Key_Temple_Portal")
        self.astarOctopusKey = AStar(self.mapaO, self.agent_octopus, "Octopus_Key")
        self.astarOctopusKeyTemple = AStar(self.mapaO, self.agent_octopus, "Octopus_Key_Temple")
        self.astarOctopusKeyTemplePortal = AStar(self.mapaO, self.agent_octopus, "Octopus_Key_Temple_Portal")

    def create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        # Frame principal dividido en dos columnas
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Columna izquierda - Visualización del mapa
        left_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, borderwidth=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        # Título del mapa
        title_label = tk.Label(left_frame, text="Visualización del Mapa",
                               font=('Arial', 16, 'bold'), bg='#34495e', fg='white')
        title_label.pack(pady=10)

        # Canvas para dibujar el mapa
        self.canvas = tk.Canvas(left_frame, width=600, height=600, bg='#ecf0f1',
                               highlightthickness=2, highlightbackground='#2c3e50')
        self.canvas.pack(pady=10, padx=10)

        # Columna derecha - Controles e información
        right_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, borderwidth=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 0))

        # Panel de controles
        controls_frame = tk.LabelFrame(right_frame, text="Controles de Simulación",
                                       font=('Arial', 12, 'bold'), bg='#34495e',
                                       fg='white', relief=tk.GROOVE, borderwidth=2)
        controls_frame.pack(fill=tk.X, padx=10, pady=10)

        # Botones de control
        btn_frame = tk.Frame(controls_frame, bg='#34495e')
        btn_frame.pack(pady=10)

        self.btn_start = tk.Button(btn_frame, text="▶ Iniciar", command=self.start_simulation,
                                   bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_start.grid(row=0, column=0, padx=5, pady=5)

        self.btn_pause = tk.Button(btn_frame, text="⏸ Pausar", command=self.pause_simulation,
                                   bg='#f39c12', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3,
                                   state=tk.DISABLED)
        self.btn_pause.grid(row=0, column=1, padx=5, pady=5)

        self.btn_reset = tk.Button(btn_frame, text="⟲ Reiniciar", command=self.reset_simulation,
                                   bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_reset.grid(row=1, column=0, padx=5, pady=5)

        self.btn_step = tk.Button(btn_frame, text="→ Paso", command=self.step_simulation,
                                  bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                                  width=12, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_step.grid(row=1, column=1, padx=5, pady=5)

        # Control de velocidad
        speed_frame = tk.Frame(controls_frame, bg='#34495e')
        speed_frame.pack(pady=10)

        tk.Label(speed_frame, text="Velocidad:", bg='#34495e', fg='white',
                font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)

        self.speed_var = tk.IntVar(value=200)
        speed_scale = tk.Scale(speed_frame, from_=50, to=500, orient=tk.HORIZONTAL,
                              variable=self.speed_var, command=self.update_speed,
                              bg='#34495e', fg='white', highlightthickness=0,
                              length=200, troughcolor='#2c3e50')
        speed_scale.pack(side=tk.LEFT, padx=5)

        # Panel de generación de PDFs
        pdf_frame = tk.LabelFrame(right_frame, text="Generación de PDFs",
                                 font=('Arial', 12, 'bold'), bg='#34495e',
                                 fg='white', relief=tk.GROOVE, borderwidth=2)
        pdf_frame.pack(fill=tk.X, padx=10, pady=10)

        pdf_btn_frame = tk.Frame(pdf_frame, bg='#34495e')
        pdf_btn_frame.pack(pady=10)

        self.btn_pdf_human = tk.Button(pdf_btn_frame, text="📄 PDF Humano",
                                       command=self.generate_pdf_human,
                                       bg='#9b59b6', fg='white', font=('Arial', 10, 'bold'),
                                       width=15, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_pdf_human.pack(pady=5)

        self.btn_pdf_octopus = tk.Button(pdf_btn_frame, text="📄 PDF Pulpo",
                                        command=self.generate_pdf_octopus,
                                        bg='#9b59b6', fg='white', font=('Arial', 10, 'bold'),
                                        width=15, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_pdf_octopus.pack(pady=5)

        self.btn_pdf_all = tk.Button(pdf_btn_frame, text="📄 Todos los PDFs",
                                     command=self.generate_all_pdfs,
                                     bg='#8e44ad', fg='white', font=('Arial', 10, 'bold'),
                                     width=15, height=2, relief=tk.RAISED, borderwidth=3)
        self.btn_pdf_all.pack(pady=5)

        # Panel de información
        info_frame = tk.LabelFrame(right_frame, text="Información de la Simulación",
                                  font=('Arial', 12, 'bold'), bg='#34495e',
                                  fg='white', relief=tk.GROOVE, borderwidth=2)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.info_text = scrolledtext.ScrolledText(info_frame, height=15, width=40,
                                                   bg='#2c3e50', fg='#ecf0f1',
                                                   font=('Courier', 9),
                                                   relief=tk.SUNKEN, borderwidth=2)
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Estadísticas
        stats_frame = tk.LabelFrame(right_frame, text="Estadísticas",
                                   font=('Arial', 12, 'bold'), bg='#34495e',
                                   fg='white', relief=tk.GROOVE, borderwidth=2)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)

        self.stats_label = tk.Label(stats_frame, text="", bg='#34495e', fg='white',
                                   font=('Courier', 9), justify=tk.LEFT)
        self.stats_label.pack(padx=10, pady=10)

    def load_images(self):
        """Carga y escala las imágenes"""
        try:
            size = (25, 25)
            self.human_img = ImageTk.PhotoImage(Image.open("./human.png").resize(size))
            self.octopus_img = ImageTk.PhotoImage(Image.open("./octopus.png").resize(size))
            self.temple_img = ImageTk.PhotoImage(Image.open("./temple.png").resize(size))
            self.portal_img = ImageTk.PhotoImage(Image.open("./portal.png").resize(size))
            self.key_img = ImageTk.PhotoImage(Image.open("./key.png").resize(size))
            self.temple_destroyed_img = ImageTk.PhotoImage(Image.open("./temple_destroid.png").resize(size))
            self.two_keys_img = ImageTk.PhotoImage(Image.open("./two_keys.png").resize(size))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las imágenes: {e}")

    def draw_map(self):
        """Dibuja el mapa en el canvas"""
        self.canvas.delete("all")
        cell_size = 30

        # Colores para diferentes tipos de terreno
        colors = {
            0: '#555555',  # Montaña
            1: '#8B4513',  # Tierra
            2: '#4169E1',  # Agua
            3: '#F4A460',  # Arena
            4: '#228B22',  # Bosque
        }

        # Dibujar el tablero
        for y in range(len(self.mapaH.board_data)):
            for x in range(len(self.mapaH.board_data[0])):
                cell_value = self.mapaH.board_data[y][x][0]
                color = colors.get(cell_value, '#FFFFFF')

                x1 = x * cell_size
                y1 = y * cell_size
                x2 = x1 + cell_size
                y2 = y1 + cell_size

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='#2c3e50')

        # Dibujar llaves
        if self.flag_HK and self.flag_OK:
            self.canvas.create_image(self.KEY[0] * cell_size + cell_size//2,
                                    self.KEY[1] * cell_size + cell_size//2,
                                    image=self.two_keys_img)
        elif self.flag_HK or self.flag_OK:
            self.canvas.create_image(self.KEY[0] * cell_size + cell_size//2,
                                    self.KEY[1] * cell_size + cell_size//2,
                                    image=self.key_img)

        # Dibujar templo
        if self.flag_HKT and self.flag_OKT:
            self.canvas.create_image(self.TEMPLE[0] * cell_size + cell_size//2,
                                    self.TEMPLE[1] * cell_size + cell_size//2,
                                    image=self.temple_img)
        else:
            self.canvas.create_image(self.TEMPLE[0] * cell_size + cell_size//2,
                                    self.TEMPLE[1] * cell_size + cell_size//2,
                                    image=self.temple_destroyed_img)

        # Dibujar portal
        self.canvas.create_image(self.PORTAL[0] * cell_size + cell_size//2,
                                self.PORTAL[1] * cell_size + cell_size//2,
                                image=self.portal_img)

        # Dibujar agentes
        if self.flag_HKTP:
            self.canvas.create_image(self.agent_human.pos_actual[0] * cell_size + cell_size//2,
                                    self.agent_human.pos_actual[1] * cell_size + cell_size//2,
                                    image=self.human_img)

        if self.flag_OKTP:
            self.canvas.create_image(self.agent_octopus.pos_actual[0] * cell_size + cell_size//2,
                                    self.agent_octopus.pos_actual[1] * cell_size + cell_size//2,
                                    image=self.octopus_img)

        self.update_stats()

    def calculate_paths(self):
        """Calcula todos los paths usando A*"""
        self.log_info("Calculando rutas con A*...")

        startHuman = self.mapaH.board_init
        startOctopus = self.mapaO.board_init

        # Paths para humano
        self.pathHumanKey = self.astarHumanKey.astar_search(startHuman, self.KEY)
        self.pathHumanKeyTemple = self.astarHumanKeyTemple.astar_search(self.KEY, self.TEMPLE)
        self.pathHumanKeyTemplePortal = self.astarHumanKeyTemplePortal.astar_search(self.TEMPLE, self.PORTAL)

        # Paths para pulpo
        self.pathOctopusKey = self.astarOctopusKey.astar_search(startOctopus, self.KEY)
        self.pathOctopusKeyTemple = self.astarOctopusKeyTemple.astar_search(self.KEY, self.TEMPLE)
        self.pathOctopusKeyTemplePortal = self.astarOctopusKeyTemplePortal.astar_search(self.TEMPLE, self.PORTAL)

        self.log_info("✓ Rutas calculadas exitosamente")
        self.log_info(f"Humano -> Llave: {len(self.pathHumanKey) if self.pathHumanKey else 0} pasos")
        self.log_info(f"Pulpo -> Llave: {len(self.pathOctopusKey) if self.pathOctopusKey else 0} pasos")

    def start_simulation(self):
        """Inicia la simulación"""
        if not self.running:
            self.running = True
            self.paused = False
            self.btn_start.config(state=tk.DISABLED)
            self.btn_pause.config(state=tk.NORMAL)
            self.log_info("=== Simulación iniciada ===")

            # Calcular paths si no existen
            if not hasattr(self, 'pathHumanKey'):
                self.calculate_paths()

            self.run_simulation()

    def pause_simulation(self):
        """Pausa/reanuda la simulación"""
        self.paused = not self.paused
        if self.paused:
            self.btn_pause.config(text="▶ Reanudar", bg='#27ae60')
            self.log_info("⏸ Simulación pausada")
        else:
            self.btn_pause.config(text="⏸ Pausar", bg='#f39c12')
            self.log_info("▶ Simulación reanudada")
            self.run_simulation()

    def reset_simulation(self):
        """Reinicia la simulación"""
        self.running = False
        self.paused = False
        self.current_step = 0

        # Resetear índices y flags
        self.path_index_HK = 0
        self.path_index_HKT = 0
        self.path_index_HKTP = 0
        self.path_index_OK = 0
        self.path_index_OKT = 0
        self.path_index_OKTP = 0

        self.flag_HK = True
        self.flag_HKT = True
        self.flag_HKTP = True
        self.flag_OK = True
        self.flag_OKT = True
        self.flag_OKTP = True

        # Reinicializar el juego
        self.initialize_game()

        # Actualizar botones
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED, text="⏸ Pausar", bg='#f39c12')

        # Limpiar info
        self.info_text.delete(1.0, tk.END)
        self.log_info("⟲ Simulación reiniciada")

        # Redibujar mapa
        self.draw_map()

    def step_simulation(self):
        """Ejecuta un paso de la simulación"""
        if not hasattr(self, 'pathHumanKey'):
            self.calculate_paths()

        self.update_agents()
        self.current_step += 1

    def run_simulation(self):
        """Ejecuta la simulación continuamente"""
        if self.running and not self.paused:
            self.update_agents()
            self.current_step += 1

            # Continuar si los agentes no han terminado
            if self.flag_HKTP or self.flag_OKTP:
                self.root.after(self.speed, self.run_simulation)
            else:
                self.running = False
                self.btn_start.config(state=tk.NORMAL)
                self.btn_pause.config(state=tk.DISABLED)
                self.log_info("=== Simulación completada ===")
                messagebox.showinfo("Simulación Completa", "¡Ambos agentes llegaron al portal!")

    def update_agents(self):
        """Actualiza la posición de los agentes"""
        # Actualizar humano
        if self.pathHumanKey is not None:
            if (self.path_index_HK < len(self.pathHumanKey)) and self.flag_HK:
                next_position = self.pathHumanKey[self.path_index_HK]
                self.agent_human.set_pos_actual(next_position)
                self.path_index_HK += 1
                if next_position == self.KEY:
                    self.flag_HK = False
                    self.log_info("🔑 Humano alcanzó la llave!")
            elif self.pathHumanKeyTemple is not None:
                if (self.path_index_HKT < len(self.pathHumanKeyTemple)) and self.flag_HKT:
                    next_position = self.pathHumanKeyTemple[self.path_index_HKT]
                    self.agent_human.set_pos_actual(next_position)
                    self.path_index_HKT += 1
                    if next_position == self.TEMPLE:
                        self.flag_HKT = False
                        self.log_info("🏛 Humano destruyó el templo!")
                elif self.pathHumanKeyTemplePortal is not None:
                    if (self.path_index_HKTP < len(self.pathHumanKeyTemplePortal)) and self.flag_HKTP:
                        next_position = self.pathHumanKeyTemplePortal[self.path_index_HKTP]
                        self.agent_human.set_pos_actual(next_position)
                        self.path_index_HKTP += 1
                        if next_position == self.PORTAL:
                            self.flag_HKTP = False
                            self.log_info("🌀 Humano llegó al portal!")

        # Actualizar pulpo
        if self.pathOctopusKey is not None:
            if (self.path_index_OK < len(self.pathOctopusKey)) and self.flag_OK:
                next_position = self.pathOctopusKey[self.path_index_OK]
                self.agent_octopus.set_pos_actual(next_position)
                self.path_index_OK += 1
                if next_position == self.KEY:
                    self.flag_OK = False
                    self.log_info("🔑 Pulpo alcanzó la llave!")
            elif self.pathOctopusKeyTemple is not None:
                if (self.path_index_OKT < len(self.pathOctopusKeyTemple)) and self.flag_OKT:
                    next_position = self.pathOctopusKeyTemple[self.path_index_OKT]
                    self.agent_octopus.set_pos_actual(next_position)
                    self.path_index_OKT += 1
                    if next_position == self.TEMPLE:
                        self.flag_OKT = False
                        self.log_info("🏛 Pulpo destruyó el templo!")
                elif self.pathOctopusKeyTemplePortal is not None:
                    if (self.path_index_OKTP < len(self.pathOctopusKeyTemplePortal)) and self.flag_OKTP:
                        next_position = self.pathOctopusKeyTemplePortal[self.path_index_OKTP]
                        self.agent_octopus.set_pos_actual(next_position)
                        self.path_index_OKTP += 1
                        if next_position == self.PORTAL:
                            self.flag_OKTP = False
                            self.log_info("🌀 Pulpo llegó al portal!")

        self.draw_map()

    def update_speed(self, value):
        """Actualiza la velocidad de la simulación"""
        self.speed = int(value)

    def update_stats(self):
        """Actualiza las estadísticas mostradas"""
        total_steps = self.path_index_HK + self.path_index_HKT + self.path_index_HKTP
        octopus_steps = self.path_index_OK + self.path_index_OKT + self.path_index_OKTP

        stats_text = f"""
Paso actual: {self.current_step}

HUMANO:
  Posición: {self.agent_human.pos_actual}
  Pasos totales: {total_steps}
  Estado: {'En portal' if not self.flag_HKTP else 'En movimiento'}

PULPO:
  Posición: {self.agent_octopus.pos_actual}
  Pasos totales: {octopus_steps}
  Estado: {'En portal' if not self.flag_OKTP else 'En movimiento'}
        """
        self.stats_label.config(text=stats_text)

    def log_info(self, message):
        """Añade un mensaje al log de información"""
        self.info_text.insert(tk.END, f"{message}\n")
        self.info_text.see(tk.END)

    def generate_pdf_human(self):
        """Genera los PDFs del árbol de decisión del humano"""
        try:
            self.log_info("Generando PDFs del Humano...")
            self.astarHumanKey.render_decision_tree("human_key")
            self.astarHumanKeyTemple.render_decision_tree("human_key_temple")
            self.astarHumanKeyTemplePortal.render_decision_tree("human_key_temple_portal")
            self.log_info("✓ PDFs del Humano generados")
            messagebox.showinfo("Éxito", "PDFs del Humano generados correctamente")
        except Exception as e:
            self.log_info(f"✗ Error generando PDFs: {e}")
            messagebox.showerror("Error", f"Error al generar PDFs: {e}")

    def generate_pdf_octopus(self):
        """Genera los PDFs del árbol de decisión del pulpo"""
        try:
            self.log_info("Generando PDFs del Pulpo...")
            self.astarOctopusKey.render_decision_tree("octopus_key")
            self.astarOctopusKeyTemple.render_decision_tree("octopus_key_temple")
            self.astarOctopusKeyTemplePortal.render_decision_tree("octopus_key_temple_portal")
            self.log_info("✓ PDFs del Pulpo generados")
            messagebox.showinfo("Éxito", "PDFs del Pulpo generados correctamente")
        except Exception as e:
            self.log_info(f"✗ Error generando PDFs: {e}")
            messagebox.showerror("Error", f"Error al generar PDFs: {e}")

    def generate_all_pdfs(self):
        """Genera todos los PDFs"""
        try:
            self.log_info("Generando todos los PDFs...")
            self.astarHumanKey.render_decision_tree("human_key")
            self.astarHumanKeyTemple.render_decision_tree("human_key_temple")
            self.astarHumanKeyTemplePortal.render_decision_tree("human_key_temple_portal")
            self.astarOctopusKey.render_decision_tree("octopus_key")
            self.astarOctopusKeyTemple.render_decision_tree("octopus_key_temple")
            self.astarOctopusKeyTemplePortal.render_decision_tree("octopus_key_temple_portal")
            self.log_info("✓ Todos los PDFs generados exitosamente")
            messagebox.showinfo("Éxito", "Todos los PDFs generados correctamente")
        except Exception as e:
            self.log_info(f"✗ Error generando PDFs: {e}")
            messagebox.showerror("Error", f"Error al generar PDFs: {e}")

def main():
    root = tk.Tk()
    app = AgentSimulatorGUI(root)
    app.draw_map()
    root.mainloop()

if __name__ == "__main__":
    main()
