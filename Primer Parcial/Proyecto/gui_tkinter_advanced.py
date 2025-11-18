import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import time
from class_Map import Board
from class_Agent import Human, Octopus
from class_Astar import AStar
from class_SearchAlgorithms import DFS, BFS, ComparisonTable

class AgentSimulatorAdvancedGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Agentes Inteligentes - A* / DFS / BFS")
        self.root.geometry("1500x850")
        self.root.configure(bg='#1a1a2e')

        # Variables de control
        self.running = False
        self.paused = False
        self.current_step = 0
        self.speed = 200

        # Coordenadas de los elementos
        self.TEMPLE = (10, 2)
        self.KEY = (7, 13)
        self.PORTAL = (10, 9)
        self.HUMAN_START = (7, 2)
        self.OCTOPUS_START = (13, 11)

        # Archivo del mapa
        self.archivo_tablero = "./board1.txt"

        # Variables de paths
        self.reset_path_indices()

        # Variable para el algoritmo seleccionado
        self.selected_algorithm = tk.StringVar(value="A*")

        # Inicializar componentes
        self.initialize_game()
        self.create_widgets()
        self.load_images()

    def reset_path_indices(self):
        """Resetea los índices de paths"""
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

    def initialize_game(self):
        """Inicializa los mapas y agentes"""
        self.mapaH = Board(self.archivo_tablero, self.HUMAN_START, self.KEY, self.PORTAL, self.TEMPLE)
        self.mapaO = Board(self.archivo_tablero, self.OCTOPUS_START, self.KEY, self.PORTAL, self.TEMPLE)

        self.agent_human = Human(self.mapaH)
        self.agent_octopus = Octopus(self.mapaO)

    def create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Columna izquierda - Visualización
        left_frame = tk.Frame(main_frame, bg='#16213e', relief=tk.RAISED, borderwidth=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        # Título
        title_label = tk.Label(left_frame, text="🤖 Simulador de Agentes Inteligentes 🤖",
                               font=('Arial', 18, 'bold'), bg='#16213e', fg='#00d4ff')
        title_label.pack(pady=10)

        # Canvas
        self.canvas = tk.Canvas(left_frame, width=650, height=650, bg='#ecf0f1',
                               highlightthickness=3, highlightbackground='#00d4ff')
        self.canvas.pack(pady=10, padx=10)

        # Columna derecha - Controles
        right_frame = tk.Frame(main_frame, bg='#16213e', relief=tk.RAISED, borderwidth=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 0))

        # Selector de algoritmo
        algo_frame = tk.LabelFrame(right_frame, text="🧠 Selección de Algoritmo",
                                  font=('Arial', 12, 'bold'), bg='#16213e',
                                  fg='#00d4ff', relief=tk.GROOVE, borderwidth=2)
        algo_frame.pack(fill=tk.X, padx=10, pady=10)

        algorithms = [("A* (A-Star)", "A*"), ("DFS (Profundidad)", "DFS"), ("BFS (Amplitud)", "BFS")]

        for i, (text, value) in enumerate(algorithms):
            rb = tk.Radiobutton(algo_frame, text=text, variable=self.selected_algorithm,
                               value=value, bg='#16213e', fg='white',
                               selectcolor='#0f3460', font=('Arial', 10),
                               activebackground='#16213e', activeforeground='#00d4ff',
                               command=self.on_algorithm_changed)
            rb.pack(anchor=tk.W, padx=20, pady=5)

        # Descripción del algoritmo
        self.algo_desc_label = tk.Label(algo_frame, text="", bg='#16213e', fg='#aaaaaa',
                                        font=('Arial', 9, 'italic'), justify=tk.LEFT, wraplength=350)
        self.algo_desc_label.pack(padx=20, pady=10)
        self.update_algorithm_description()

        # Controles de simulación
        controls_frame = tk.LabelFrame(right_frame, text="🎮 Controles",
                                      font=('Arial', 12, 'bold'), bg='#16213e',
                                      fg='#00d4ff', relief=tk.GROOVE, borderwidth=2)
        controls_frame.pack(fill=tk.X, padx=10, pady=10)

        btn_frame = tk.Frame(controls_frame, bg='#16213e')
        btn_frame.pack(pady=10)

        self.btn_start = tk.Button(btn_frame, text="▶ Iniciar", command=self.start_simulation,
                                   bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3,
                                   cursor='hand2')
        self.btn_start.grid(row=0, column=0, padx=5, pady=5)

        self.btn_pause = tk.Button(btn_frame, text="⏸ Pausar", command=self.pause_simulation,
                                   bg='#f39c12', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3,
                                   state=tk.DISABLED, cursor='hand2')
        self.btn_pause.grid(row=0, column=1, padx=5, pady=5)

        self.btn_reset = tk.Button(btn_frame, text="⟲ Reiniciar", command=self.reset_simulation,
                                   bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                                   width=12, height=2, relief=tk.RAISED, borderwidth=3,
                                   cursor='hand2')
        self.btn_reset.grid(row=1, column=0, padx=5, pady=5)

        self.btn_step = tk.Button(btn_frame, text="→ Paso", command=self.step_simulation,
                                  bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                                  width=12, height=2, relief=tk.RAISED, borderwidth=3,
                                  cursor='hand2')
        self.btn_step.grid(row=1, column=1, padx=5, pady=5)

        # Velocidad
        speed_frame = tk.Frame(controls_frame, bg='#16213e')
        speed_frame.pack(pady=10)

        tk.Label(speed_frame, text="⚡ Velocidad:", bg='#16213e', fg='white',
                font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)

        self.speed_var = tk.IntVar(value=200)
        speed_scale = tk.Scale(speed_frame, from_=50, to=500, orient=tk.HORIZONTAL,
                              variable=self.speed_var, command=self.update_speed,
                              bg='#16213e', fg='white', highlightthickness=0,
                              length=200, troughcolor='#0f3460')
        speed_scale.pack(side=tk.LEFT, padx=5)

        # Botón de comparación
        self.btn_compare = tk.Button(controls_frame, text="📊 Comparar Algoritmos",
                                     command=self.compare_algorithms,
                                     bg='#9b59b6', fg='white', font=('Arial', 10, 'bold'),
                                     width=25, height=2, relief=tk.RAISED, borderwidth=3,
                                     cursor='hand2')
        self.btn_compare.pack(pady=10)

        # PDFs
        pdf_frame = tk.LabelFrame(right_frame, text="📄 Generación de PDFs",
                                 font=('Arial', 12, 'bold'), bg='#16213e',
                                 fg='#00d4ff', relief=tk.GROOVE, borderwidth=2)
        pdf_frame.pack(fill=tk.X, padx=10, pady=10)

        pdf_btn_frame = tk.Frame(pdf_frame, bg='#16213e')
        pdf_btn_frame.pack(pady=10)

        tk.Button(pdf_btn_frame, text="📄 PDF Humano", command=self.generate_pdf_human,
                 bg='#8e44ad', fg='white', font=('Arial', 9, 'bold'),
                 width=15, height=2, cursor='hand2').pack(pady=3)

        tk.Button(pdf_btn_frame, text="📄 PDF Pulpo", command=self.generate_pdf_octopus,
                 bg='#8e44ad', fg='white', font=('Arial', 9, 'bold'),
                 width=15, height=2, cursor='hand2').pack(pady=3)

        tk.Button(pdf_btn_frame, text="📄 Todos los PDFs", command=self.generate_all_pdfs,
                 bg='#6c3483', fg='white', font=('Arial', 9, 'bold'),
                 width=15, height=2, cursor='hand2').pack(pady=3)

        # Información
        info_frame = tk.LabelFrame(right_frame, text="ℹ️ Registro de Eventos",
                                  font=('Arial', 12, 'bold'), bg='#16213e',
                                  fg='#00d4ff', relief=tk.GROOVE, borderwidth=2)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.info_text = scrolledtext.ScrolledText(info_frame, height=10, width=40,
                                                   bg='#0f3460', fg='#ecf0f1',
                                                   font=('Courier', 9),
                                                   relief=tk.SUNKEN, borderwidth=2,
                                                   insertbackground='white')
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Estadísticas
        stats_frame = tk.LabelFrame(right_frame, text="📈 Estadísticas",
                                   font=('Arial', 12, 'bold'), bg='#16213e',
                                   fg='#00d4ff', relief=tk.GROOVE, borderwidth=2)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)

        self.stats_label = tk.Label(stats_frame, text="", bg='#16213e', fg='white',
                                   font=('Courier', 9), justify=tk.LEFT)
        self.stats_label.pack(padx=10, pady=10)

    def load_images(self):
        """Carga las imágenes"""
        try:
            size = (28, 28)
            self.human_img = ImageTk.PhotoImage(Image.open("./human.png").resize(size))
            self.octopus_img = ImageTk.PhotoImage(Image.open("./octopus.png").resize(size))
            self.temple_img = ImageTk.PhotoImage(Image.open("./temple.png").resize(size))
            self.portal_img = ImageTk.PhotoImage(Image.open("./portal.png").resize(size))
            self.key_img = ImageTk.PhotoImage(Image.open("./key.png").resize(size))
            self.temple_destroyed_img = ImageTk.PhotoImage(Image.open("./temple_destroid.png").resize(size))
            self.two_keys_img = ImageTk.PhotoImage(Image.open("./two_keys.png").resize(size))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las imágenes: {e}")

    def update_algorithm_description(self):
        """Actualiza la descripción del algoritmo seleccionado"""
        descriptions = {
            "A*": "Algoritmo óptimo que usa heurística\n(distancia Manhattan) para encontrar\nel camino más corto eficientemente.",
            "DFS": "Búsqueda en profundidad. Explora\nuna rama completamente antes de\nretroceder. No garantiza el camino\nmás corto.",
            "BFS": "Búsqueda en amplitud. Explora\nnivel por nivel. Garantiza el camino\nmás corto en grafos no ponderados."
        }
        self.algo_desc_label.config(text=descriptions.get(self.selected_algorithm.get(), ""))

    def on_algorithm_changed(self):
        """Se llama cuando cambia el algoritmo seleccionado"""
        self.update_algorithm_description()
        if hasattr(self, 'pathHumanKey'):
            # Si ya hay una simulación, reiniciar
            self.log_info(f"Algoritmo cambiado a: {self.selected_algorithm.get()}")

    def draw_map(self):
        """Dibuja el mapa"""
        self.canvas.delete("all")
        cell_size = 33

        colors = {
            0: '#555555',  # Montaña
            1: '#8B4513',  # Tierra
            2: '#4169E1',  # Agua
            3: '#F4A460',  # Arena
            4: '#228B22',  # Bosque
        }

        # Dibujar tablero
        for y in range(len(self.mapaH.board_data)):
            for x in range(len(self.mapaH.board_data[0])):
                cell_value = self.mapaH.board_data[y][x][0]
                color = colors.get(cell_value, '#FFFFFF')

                x1, y1 = x * cell_size, y * cell_size
                x2, y2 = x1 + cell_size, y1 + cell_size

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color,
                                            outline='#2c3e50', width=1)

        # Dibujar elementos
        offset = cell_size // 2

        if self.flag_HK and self.flag_OK:
            self.canvas.create_image(self.KEY[0] * cell_size + offset,
                                    self.KEY[1] * cell_size + offset,
                                    image=self.two_keys_img)
        elif self.flag_HK or self.flag_OK:
            self.canvas.create_image(self.KEY[0] * cell_size + offset,
                                    self.KEY[1] * cell_size + offset,
                                    image=self.key_img)

        if self.flag_HKT and self.flag_OKT:
            self.canvas.create_image(self.TEMPLE[0] * cell_size + offset,
                                    self.TEMPLE[1] * cell_size + offset,
                                    image=self.temple_img)
        else:
            self.canvas.create_image(self.TEMPLE[0] * cell_size + offset,
                                    self.TEMPLE[1] * cell_size + offset,
                                    image=self.temple_destroyed_img)

        self.canvas.create_image(self.PORTAL[0] * cell_size + offset,
                                self.PORTAL[1] * cell_size + offset,
                                image=self.portal_img)

        if self.flag_HKTP:
            self.canvas.create_image(self.agent_human.pos_actual[0] * cell_size + offset,
                                    self.agent_human.pos_actual[1] * cell_size + offset,
                                    image=self.human_img)

        if self.flag_OKTP:
            self.canvas.create_image(self.agent_octopus.pos_actual[0] * cell_size + offset,
                                    self.agent_octopus.pos_actual[1] * cell_size + offset,
                                    image=self.octopus_img)

        self.update_stats()

    def calculate_paths(self):
        """Calcula los paths usando el algoritmo seleccionado"""
        algo = self.selected_algorithm.get()
        self.log_info(f"🔍 Calculando rutas con {algo}...")

        startHuman = self.mapaH.board_init
        startOctopus = self.mapaO.board_init

        # Crear instancias según el algoritmo
        if algo == "A*":
            self.create_astar_instances()
            self.pathHumanKey = self.searchers_human[0].astar_search(startHuman, self.KEY)
            self.pathHumanKeyTemple = self.searchers_human[1].astar_search(self.KEY, self.TEMPLE)
            self.pathHumanKeyTemplePortal = self.searchers_human[2].astar_search(self.TEMPLE, self.PORTAL)
            self.pathOctopusKey = self.searchers_octopus[0].astar_search(startOctopus, self.KEY)
            self.pathOctopusKeyTemple = self.searchers_octopus[1].astar_search(self.KEY, self.TEMPLE)
            self.pathOctopusKeyTemplePortal = self.searchers_octopus[2].astar_search(self.TEMPLE, self.PORTAL)

        elif algo == "DFS":
            self.create_dfs_instances()
            self.pathHumanKey = self.searchers_human[0].dfs_search(startHuman, self.KEY)
            self.pathHumanKeyTemple = self.searchers_human[1].dfs_search(self.KEY, self.TEMPLE)
            self.pathHumanKeyTemplePortal = self.searchers_human[2].dfs_search(self.TEMPLE, self.PORTAL)
            self.pathOctopusKey = self.searchers_octopus[0].dfs_search(startOctopus, self.KEY)
            self.pathOctopusKeyTemple = self.searchers_octopus[1].dfs_search(self.KEY, self.TEMPLE)
            self.pathOctopusKeyTemplePortal = self.searchers_octopus[2].dfs_search(self.TEMPLE, self.PORTAL)

        elif algo == "BFS":
            self.create_bfs_instances()
            self.pathHumanKey = self.searchers_human[0].bfs_search(startHuman, self.KEY)
            self.pathHumanKeyTemple = self.searchers_human[1].bfs_search(self.KEY, self.TEMPLE)
            self.pathHumanKeyTemplePortal = self.searchers_human[2].bfs_search(self.TEMPLE, self.PORTAL)
            self.pathOctopusKey = self.searchers_octopus[0].bfs_search(startOctopus, self.KEY)
            self.pathOctopusKeyTemple = self.searchers_octopus[1].bfs_search(self.KEY, self.TEMPLE)
            self.pathOctopusKeyTemplePortal = self.searchers_octopus[2].bfs_search(self.TEMPLE, self.PORTAL)

        self.log_info(f"✅ Rutas calculadas con {algo}")
        if self.pathHumanKey:
            self.log_info(f"👤 Humano → Llave: {len(self.pathHumanKey)} pasos")
        if self.pathOctopusKey:
            self.log_info(f"🐙 Pulpo → Llave: {len(self.pathOctopusKey)} pasos")

    def create_astar_instances(self):
        """Crea instancias de A*"""
        self.searchers_human = [
            AStar(self.mapaH, self.agent_human, "Human_Key"),
            AStar(self.mapaH, self.agent_human, "Human_Key_Temple"),
            AStar(self.mapaH, self.agent_human, "Human_Key_Temple_Portal")
        ]
        self.searchers_octopus = [
            AStar(self.mapaO, self.agent_octopus, "Octopus_Key"),
            AStar(self.mapaO, self.agent_octopus, "Octopus_Key_Temple"),
            AStar(self.mapaO, self.agent_octopus, "Octopus_Key_Temple_Portal")
        ]

    def create_dfs_instances(self):
        """Crea instancias de DFS"""
        self.searchers_human = [
            DFS(self.mapaH, self.agent_human, "DFS_Human_Key"),
            DFS(self.mapaH, self.agent_human, "DFS_Human_Key_Temple"),
            DFS(self.mapaH, self.agent_human, "DFS_Human_Key_Temple_Portal")
        ]
        self.searchers_octopus = [
            DFS(self.mapaO, self.agent_octopus, "DFS_Octopus_Key"),
            DFS(self.mapaO, self.agent_octopus, "DFS_Octopus_Key_Temple"),
            DFS(self.mapaO, self.agent_octopus, "DFS_Octopus_Key_Temple_Portal")
        ]

    def create_bfs_instances(self):
        """Crea instancias de BFS"""
        self.searchers_human = [
            BFS(self.mapaH, self.agent_human, "BFS_Human_Key"),
            BFS(self.mapaH, self.agent_human, "BFS_Human_Key_Temple"),
            BFS(self.mapaH, self.agent_human, "BFS_Human_Key_Temple_Portal")
        ]
        self.searchers_octopus = [
            BFS(self.mapaO, self.agent_octopus, "BFS_Octopus_Key"),
            BFS(self.mapaO, self.agent_octopus, "BFS_Octopus_Key_Temple"),
            BFS(self.mapaO, self.agent_octopus, "BFS_Octopus_Key_Temple_Portal")
        ]

    def compare_algorithms(self):
        """Compara los tres algoritmos"""
        self.log_info("📊 Iniciando comparación de algoritmos...")

        # Crear mapas frescos para comparación justa
        temp_mapaH = Board(self.archivo_tablero, self.HUMAN_START, self.KEY, self.PORTAL, self.TEMPLE)
        temp_agent = Human(temp_mapaH)

        results = ComparisonTable.compare_algorithms(
            temp_mapaH, temp_agent,
            self.HUMAN_START, self.KEY
        )

        # Mostrar resultados en el log
        self.log_info("\n" + "="*40)
        self.log_info("COMPARACIÓN: Humano → Llave")
        self.log_info("="*40)

        for algo, stats in results.items():
            self.log_info(f"\n{algo}:")
            self.log_info(f"  Longitud: {stats['path_length']} pasos")
            self.log_info(f"  Nodos explorados: {stats['nodes_explored']}")
            self.log_info(f"  Tiempo: {stats['time']:.6f} s")

        # También imprimir en consola
        ComparisonTable.print_comparison(results)

        messagebox.showinfo("Comparación Completa",
                          "Los resultados se han mostrado en el\nregistro de eventos y en la consola.")

    def start_simulation(self):
        """Inicia la simulación"""
        if not self.running:
            self.running = True
            self.paused = False
            self.btn_start.config(state=tk.DISABLED)
            self.btn_pause.config(state=tk.NORMAL)
            self.log_info(f"▶️ Simulación iniciada con {self.selected_algorithm.get()}")

            if not hasattr(self, 'pathHumanKey'):
                self.calculate_paths()

            self.run_simulation()

    def pause_simulation(self):
        """Pausa/reanuda"""
        self.paused = not self.paused
        if self.paused:
            self.btn_pause.config(text="▶ Reanudar", bg='#27ae60')
            self.log_info("⏸️ Pausado")
        else:
            self.btn_pause.config(text="⏸ Pausar", bg='#f39c12')
            self.log_info("▶️ Reanudado")
            self.run_simulation()

    def reset_simulation(self):
        """Reinicia"""
        self.running = False
        self.paused = False
        self.current_step = 0
        self.reset_path_indices()
        self.initialize_game()

        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED, text="⏸ Pausar", bg='#f39c12')

        if hasattr(self, 'pathHumanKey'):
            delattr(self, 'pathHumanKey')

        self.info_text.delete(1.0, tk.END)
        self.log_info("🔄 Reiniciado")
        self.draw_map()

    def step_simulation(self):
        """Paso a paso"""
        if not hasattr(self, 'pathHumanKey'):
            self.calculate_paths()

        self.update_agents()
        self.current_step += 1

    def run_simulation(self):
        """Ejecuta la simulación"""
        if self.running and not self.paused:
            self.update_agents()
            self.current_step += 1

            if self.flag_HKTP or self.flag_OKTP:
                self.root.after(self.speed, self.run_simulation)
            else:
                self.running = False
                self.btn_start.config(state=tk.NORMAL)
                self.btn_pause.config(state=tk.DISABLED)
                self.log_info("🏁 ¡Simulación completada!")
                messagebox.showinfo("Completado", "¡Ambos agentes llegaron al portal!")

    def update_agents(self):
        """Actualiza posiciones de agentes"""
        # Humano
        if self.pathHumanKey is not None:
            if (self.path_index_HK < len(self.pathHumanKey)) and self.flag_HK:
                next_position = self.pathHumanKey[self.path_index_HK]
                self.agent_human.set_pos_actual(next_position)
                self.path_index_HK += 1
                if next_position == self.KEY:
                    self.flag_HK = False
                    self.log_info("🔑 Humano → Llave")
            elif self.pathHumanKeyTemple is not None:
                if (self.path_index_HKT < len(self.pathHumanKeyTemple)) and self.flag_HKT:
                    next_position = self.pathHumanKeyTemple[self.path_index_HKT]
                    self.agent_human.set_pos_actual(next_position)
                    self.path_index_HKT += 1
                    if next_position == self.TEMPLE:
                        self.flag_HKT = False
                        self.log_info("🏛️ Humano → Templo")
                elif self.pathHumanKeyTemplePortal is not None:
                    if (self.path_index_HKTP < len(self.pathHumanKeyTemplePortal)) and self.flag_HKTP:
                        next_position = self.pathHumanKeyTemplePortal[self.path_index_HKTP]
                        self.agent_human.set_pos_actual(next_position)
                        self.path_index_HKTP += 1
                        if next_position == self.PORTAL:
                            self.flag_HKTP = False
                            self.log_info("🌀 Humano → Portal")

        # Pulpo
        if self.pathOctopusKey is not None:
            if (self.path_index_OK < len(self.pathOctopusKey)) and self.flag_OK:
                next_position = self.pathOctopusKey[self.path_index_OK]
                self.agent_octopus.set_pos_actual(next_position)
                self.path_index_OK += 1
                if next_position == self.KEY:
                    self.flag_OK = False
                    self.log_info("🔑 Pulpo → Llave")
            elif self.pathOctopusKeyTemple is not None:
                if (self.path_index_OKT < len(self.pathOctopusKeyTemple)) and self.flag_OKT:
                    next_position = self.pathOctopusKeyTemple[self.path_index_OKT]
                    self.agent_octopus.set_pos_actual(next_position)
                    self.path_index_OKT += 1
                    if next_position == self.TEMPLE:
                        self.flag_OKT = False
                        self.log_info("🏛️ Pulpo → Templo")
                elif self.pathOctopusKeyTemplePortal is not None:
                    if (self.path_index_OKTP < len(self.pathOctopusKeyTemplePortal)) and self.flag_OKTP:
                        next_position = self.pathOctopusKeyTemplePortal[self.path_index_OKTP]
                        self.agent_octopus.set_pos_actual(next_position)
                        self.path_index_OKTP += 1
                        if next_position == self.PORTAL:
                            self.flag_OKTP = False
                            self.log_info("🌀 Pulpo → Portal")

        self.draw_map()

    def update_speed(self, value):
        """Actualiza velocidad"""
        self.speed = int(value)

    def update_stats(self):
        """Actualiza estadísticas"""
        h_steps = self.path_index_HK + self.path_index_HKT + self.path_index_HKTP
        o_steps = self.path_index_OK + self.path_index_OKT + self.path_index_OKTP

        stats = f"""
Algoritmo: {self.selected_algorithm.get()}
Paso: {self.current_step}

👤 HUMANO:
  Pos: {self.agent_human.pos_actual}
  Pasos: {h_steps}
  Estado: {'✅ Portal' if not self.flag_HKTP else '🏃 Moviendo'}

🐙 PULPO:
  Pos: {self.agent_octopus.pos_actual}
  Pasos: {o_steps}
  Estado: {'✅ Portal' if not self.flag_OKTP else '🏃 Moviendo'}
        """
        self.stats_label.config(text=stats)

    def log_info(self, message):
        """Log de información"""
        self.info_text.insert(tk.END, f"{message}\n")
        self.info_text.see(tk.END)

    def generate_pdf_human(self):
        """PDFs humano"""
        try:
            self.log_info("📄 Generando PDFs del Humano...")
            for searcher in self.searchers_human:
                searcher.render_decision_tree(searcher.graph.name)
            self.log_info("✅ PDFs Humano generados")
            messagebox.showinfo("Éxito", "PDFs del Humano generados")
        except Exception as e:
            self.log_info(f"❌ Error: {e}")
            messagebox.showerror("Error", str(e))

    def generate_pdf_octopus(self):
        """PDFs pulpo"""
        try:
            self.log_info("📄 Generando PDFs del Pulpo...")
            for searcher in self.searchers_octopus:
                searcher.render_decision_tree(searcher.graph.name)
            self.log_info("✅ PDFs Pulpo generados")
            messagebox.showinfo("Éxito", "PDFs del Pulpo generados")
        except Exception as e:
            self.log_info(f"❌ Error: {e}")
            messagebox.showerror("Error", str(e))

    def generate_all_pdfs(self):
        """Todos los PDFs"""
        try:
            self.log_info("📄 Generando todos los PDFs...")
            for searcher in self.searchers_human + self.searchers_octopus:
                searcher.render_decision_tree(searcher.graph.name)
            self.log_info("✅ Todos los PDFs generados")
            messagebox.showinfo("Éxito", "Todos los PDFs generados")
        except Exception as e:
            self.log_info(f"❌ Error: {e}")
            messagebox.showerror("Error", str(e))


def main():
    root = tk.Tk()
    app = AgentSimulatorAdvancedGUI(root)
    app.draw_map()
    root.mainloop()

if __name__ == "__main__":
    main()
