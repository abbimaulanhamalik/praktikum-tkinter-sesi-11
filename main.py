"""
Aplikasi Pendaftaran Kegiatan Mahasiswa
Praktikum Pemrograman Berorientasi Objek - Sesi 11
Topik: Advanced Widgets dan Event Handling (Python Tkinter)

Identitas Mahasiswa (lengkapi sesuai data Anda):
- Nama    : [Nama Lengkap]
- NIM     : [NIM]
- Kelas   : [Kelas]
- Tanggal : [Tanggal Pengerjaan]
"""

import tkinter as tk
from tkinter import messagebox, ttk


class PendaftaranKegiatanApp:
    """Aplikasi GUI Pendaftaran Kegiatan Mahasiswa berbasis Tkinter."""

    DAFTAR_PRODI = (
        "Teknik Informatika",
        "Sistem Informasi",
        "Teknik Komputer",
        "Sains Data",
        "Manajemen Informatika",
    )

    DAFTAR_KEGIATAN = (
        "Organisasi Mahasiswa (BEM / HIMA)",
        "UKM Riset & Pemrograman",
        "UKM Olahraga",
        "UKM Seni & Musik",
        "Relawan Sosial & Pengabdian",
        "Kewirausahaan Mahasiswa",
    )

    # Palet warna antarmuka modern & ergonomis
    BG_APP = "#F1F5F9"
    BG_CARD = "#FFFFFF"
    BG_HEADER = "#1E293B"
    BG_SUMMARY = "#F8FAFC"
    TEXT_PRIMARY = "#0F172A"
    TEXT_MUTED = "#475569"
    ACCENT_PRIMARY = "#2563EB"
    ACCENT_PRIMARY_HOVER = "#1D4ED8"
    BORDER_COLOR = "#CBD5E1"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Pendaftaran Kegiatan Mahasiswa - Praktikum Sesi 11")
        self.root.configure(bg=self.BG_APP)
        self.root.minsize(920, 620)

        self.about_window: tk.Toplevel | None = None
        self._syncing_kegiatan = False

        # Variabel state formulir
        self.var_nama = tk.StringVar()
        self.var_prodi = tk.StringVar(value=self.DAFTAR_PRODI[0])
        self.var_gender = tk.StringVar(value="Laki-laki")
        self.var_status_kegiatan = tk.StringVar(value="Dipilih: 0 kegiatan")
        self.kegiatan_vars: list[tk.BooleanVar] = [
            tk.BooleanVar(value=False) for _ in self.DAFTAR_KEGIATAN
        ]

        self._setup_styles()
        self._build_menu()
        self._build_layout()
        self._bind_events()
        self._center_window(self.root, 980, 660)
        self._reset_summary_placeholder()
        self.entry_nama.focus_set()

    def _setup_styles(self) -> None:
        """Mengonfigurasi tema dan gaya widget ttk."""
        style = ttk.Style(self.root)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        base_font = ("Segoe UI", 10)
        label_font = ("Segoe UI", 10, "bold")
        section_font = ("Segoe UI", 10, "bold")

        style.configure("App.TFrame", background=self.BG_APP)
        style.configure("Card.TFrame", background=self.BG_CARD)
        style.configure(
            "Section.TLabelframe",
            background=self.BG_CARD,
            bordercolor=self.BORDER_COLOR,
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "Section.TLabelframe.Label",
            background=self.BG_CARD,
            foreground=self.TEXT_PRIMARY,
            font=section_font,
        )
        style.configure(
            "Field.TLabel",
            background=self.BG_CARD,
            foreground=self.TEXT_PRIMARY,
            font=label_font,
        )
        style.configure(
            "Hint.TLabel",
            background=self.BG_CARD,
            foreground=self.TEXT_MUTED,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Card.TRadiobutton",
            background=self.BG_CARD,
            foreground=self.TEXT_PRIMARY,
            font=base_font,
        )
        style.configure(
            "Card.TCheckbutton",
            background=self.BG_CARD,
            foreground=self.TEXT_PRIMARY,
            font=base_font,
        )
        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(16, 8),
            background=self.ACCENT_PRIMARY,
            foreground="#FFFFFF",
            borderwidth=0,
        )
        style.map(
            "Primary.TButton",
            background=[("active", self.ACCENT_PRIMARY_HOVER)],
            foreground=[("active", "#FFFFFF")],
        )
        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 10),
            padding=(16, 8),
        )

    def _build_menu(self) -> None:
        """Membuat menu bar dengan menu File dan Bantuan."""
        menubar = tk.Menu(self.root)

        menu_file = tk.Menu(menubar, tearoff=0)
        menu_file.add_command(
            label="Reset Formulir",
            accelerator="Ctrl+R",
            command=self.reset_form,
        )
        menu_file.add_separator()
        menu_file.add_command(
            label="Keluar / Exit",
            accelerator="Ctrl+Q",
            command=self.exit_app,
        )
        menubar.add_cascade(label="File", menu=menu_file)

        menu_bantuan = tk.Menu(menubar, tearoff=0)
        menu_bantuan.add_command(
            label="Tentang Aplikasi (About)",
            accelerator="F1",
            command=self.open_about_window,
        )
        menubar.add_cascade(label="Bantuan", menu=menu_bantuan)

        self.root.config(menu=menubar)

    def _build_layout(self) -> None:
        """Menyusun tata letak utama menggunakan Frame, pack, dan grid."""
        # Header Banner
        header_frame = tk.Frame(self.root, bg=self.BG_HEADER, padx=24, pady=16)
        header_frame.pack(fill="x", side="top")

        tk.Label(
            header_frame,
            text="Pendaftaran Kegiatan Mahasiswa",
            bg=self.BG_HEADER,
            fg="#FFFFFF",
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w")

        tk.Label(
            header_frame,
            text="Lengkapi formulir di sebelah kiri, pilih satu atau lebih kegiatan, lalu tekan Submit (atau Enter).",
            bg=self.BG_HEADER,
            fg="#CBD5E1",
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(2, 0))

        # Container Utama (2 kolom: Formulir kiri, Ringkasan kanan)
        main_frame = ttk.Frame(self.root, style="App.TFrame", padding=18)
        main_frame.pack(fill="both", expand=True)
        main_frame.columnconfigure(0, weight=3, uniform="col")
        main_frame.columnconfigure(1, weight=2, uniform="col")
        main_frame.rowconfigure(0, weight=1)

        self._build_form_panel(main_frame)
        self._build_summary_panel(main_frame)

        # Footer status bar
        footer_frame = tk.Frame(self.root, bg="#E2E8F0", padx=20, pady=6)
        footer_frame.pack(fill="x", side="bottom")
        tk.Label(
            footer_frame,
            text="Pintasan: [Enter] Submit Formulir  |  [Ctrl+Enter] Submit dari kolom Alasan  |  [Ctrl+R] Reset  |  [F1] About  |  [Ctrl+Q] Keluar",
            bg="#E2E8F0",
            fg="#334155",
            font=("Segoe UI", 8),
        ).pack(anchor="w")

    def _build_form_panel(self, parent: ttk.Frame) -> None:
        """Membangun panel formulir pendaftaran di kolom kiri."""
        form_card = ttk.Labelframe(
            parent,
            text=" Formulir Pendaftaran ",
            style="Section.TLabelframe",
            padding=16,
        )
        form_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        form_card.columnconfigure(1, weight=1)

        # 1. Nama Lengkap (Entry)
        ttk.Label(form_card, text="Nama Lengkap *", style="Field.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 10), padx=(0, 12)
        )
        self.entry_nama = ttk.Entry(
            form_card, textvariable=self.var_nama, font=("Segoe UI", 10)
        )
        self.entry_nama.grid(row=0, column=1, sticky="ew", pady=(0, 10))

        # 2. Program Studi (Combobox)
        ttk.Label(form_card, text="Program Studi", style="Field.TLabel").grid(
            row=1, column=0, sticky="w", pady=(0, 10), padx=(0, 12)
        )
        self.combo_prodi = ttk.Combobox(
            form_card,
            textvariable=self.var_prodi,
            values=self.DAFTAR_PRODI,
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.combo_prodi.grid(row=1, column=1, sticky="ew", pady=(0, 10))

        # 3. Jenis Kelamin (Radiobutton)
        ttk.Label(form_card, text="Jenis Kelamin", style="Field.TLabel").grid(
            row=2, column=0, sticky="w", pady=(0, 10), padx=(0, 12)
        )
        gender_frame = ttk.Frame(form_card, style="Card.TFrame")
        gender_frame.grid(row=2, column=1, sticky="w", pady=(0, 10))

        ttk.Radiobutton(
            gender_frame,
            text="Laki-laki",
            variable=self.var_gender,
            value="Laki-laki",
            style="Card.TRadiobutton",
        ).pack(side="left", padx=(0, 18))
        ttk.Radiobutton(
            gender_frame,
            text="Perempuan",
            variable=self.var_gender,
            value="Perempuan",
            style="Card.TRadiobutton",
        ).pack(side="left")

        # 4. Pilihan Kegiatan (Checkbutton + Listbox tersinkronisasi)
        ttk.Label(form_card, text="Pilihan Kegiatan *", style="Field.TLabel").grid(
            row=3, column=0, sticky="nw", pady=(4, 4), padx=(0, 12)
        )

        kegiatan_container = ttk.Frame(form_card, style="Card.TFrame")
        kegiatan_container.grid(row=3, column=1, sticky="nsew", pady=(0, 10))
        kegiatan_container.columnconfigure(0, weight=1)
        kegiatan_container.columnconfigure(1, weight=1)

        check_frame = ttk.Frame(kegiatan_container, style="Card.TFrame")
        check_frame.grid(row=0, column=0, sticky="nw", padx=(0, 10))

        for idx, nama_kegiatan in enumerate(self.DAFTAR_KEGIATAN):
            cb = ttk.Checkbutton(
                check_frame,
                text=nama_kegiatan,
                variable=self.kegiatan_vars[idx],
                style="Card.TCheckbutton",
                command=lambda i=idx: self._on_checkbutton_toggle(i),
            )
            cb.pack(anchor="w", pady=2)

        listbox_frame = ttk.Frame(kegiatan_container, style="Card.TFrame")
        listbox_frame.grid(row=0, column=1, sticky="nsew")

        ttk.Label(
            listbox_frame,
            text="Daftar Kegiatan (Listbox):",
            style="Hint.TLabel",
        ).pack(anchor="w", pady=(0, 4))

        self.listbox_kegiatan = tk.Listbox(
            listbox_frame,
            selectmode=tk.MULTIPLE,
            exportselection=False,
            height=6,
            font=("Segoe UI", 9),
            bg="#F8FAFC",
            fg=self.TEXT_PRIMARY,
            selectbackground=self.ACCENT_PRIMARY,
            selectforeground="#FFFFFF",
            relief="solid",
            borderwidth=1,
            highlightthickness=0,
        )
        for item in self.DAFTAR_KEGIATAN:
            self.listbox_kegiatan.insert(tk.END, item)
        self.listbox_kegiatan.pack(fill="both", expand=True)

        ttk.Label(
            listbox_frame,
            textvariable=self.var_status_kegiatan,
            style="Hint.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        # 5. Alasan Mengikuti Kegiatan (Text + Scrollbar)
        ttk.Label(form_card, text="Alasan Mengikuti", style="Field.TLabel").grid(
            row=4, column=0, sticky="nw", pady=(4, 0), padx=(0, 12)
        )

        alasan_frame = ttk.Frame(form_card, style="Card.TFrame")
        alasan_frame.grid(row=4, column=1, sticky="nsew", pady=(0, 12))
        alasan_frame.columnconfigure(0, weight=1)
        alasan_frame.rowconfigure(0, weight=1)
        form_card.rowconfigure(4, weight=1)

        self.txt_alasan = tk.Text(
            alasan_frame,
            height=5,
            wrap="word",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg=self.TEXT_PRIMARY,
            relief="solid",
            borderwidth=1,
            padx=8,
            pady=6,
        )
        self.txt_alasan.grid(row=0, column=0, sticky="nsew")

        alasan_scroll = ttk.Scrollbar(
            alasan_frame, orient="vertical", command=self.txt_alasan.yview
        )
        alasan_scroll.grid(row=0, column=1, sticky="ns")
        self.txt_alasan.configure(yscrollcommand=alasan_scroll.set)

        # 6. Tombol Submit dan Reset
        btn_frame = ttk.Frame(form_card, style="Card.TFrame")
        btn_frame.grid(row=5, column=1, sticky="e", pady=(4, 0))

        self.btn_reset = ttk.Button(
            btn_frame,
            text="Reset",
            style="Secondary.TButton",
            command=self.reset_form,
        )
        self.btn_reset.pack(side="left", padx=(0, 10))

        self.btn_submit = ttk.Button(
            btn_frame,
            text="Submit",
            style="Primary.TButton",
            command=self.submit_form,
        )
        self.btn_submit.pack(side="left")

    def _build_summary_panel(self, parent: ttk.Frame) -> None:
        """Membangun panel ringkasan pendaftaran di kolom kanan."""
        summary_card = ttk.Labelframe(
            parent,
            text=" Ringkasan Pendaftaran ",
            style="Section.TLabelframe",
            padding=16,
        )
        summary_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        summary_card.rowconfigure(1, weight=1)
        summary_card.columnconfigure(0, weight=1)

        ttk.Label(
            summary_card,
            text="Hasil validasi dan data pendaftaran akan ditampilkan di area ini:",
            style="Hint.TLabel",
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        text_container = ttk.Frame(summary_card, style="Card.TFrame")
        text_container.grid(row=1, column=0, sticky="nsew")
        text_container.rowconfigure(0, weight=1)
        text_container.columnconfigure(0, weight=1)

        self.txt_summary = tk.Text(
            text_container,
            wrap="word",
            font=("Consolas", 10),
            bg=self.BG_SUMMARY,
            fg=self.TEXT_PRIMARY,
            relief="solid",
            borderwidth=1,
            padx=12,
            pady=12,
            state="disabled",
        )
        self.txt_summary.grid(row=0, column=0, sticky="nsew")

        summary_scroll = ttk.Scrollbar(
            text_container, orient="vertical", command=self.txt_summary.yview
        )
        summary_scroll.grid(row=0, column=1, sticky="ns")
        self.txt_summary.configure(yscrollcommand=summary_scroll.set)

    def _bind_events(self) -> None:
        """Mendaftarkan event keyboard dan interaksi Listbox."""
        self.listbox_kegiatan.bind("<<ListboxSelect>>", self._on_listbox_select)
        self.root.bind("<Return>", self._on_enter_key)
        self.txt_alasan.bind("<Control-Return>", lambda _e: self.submit_form())
        self.root.bind("<Control-r>", lambda _e: self.reset_form())
        self.root.bind("<Control-R>", lambda _e: self.reset_form())
        self.root.bind("<Control-q>", lambda _e: self.exit_app())
        self.root.bind("<Control-Q>", lambda _e: self.exit_app())
        self.root.bind("<F1>", lambda _e: self.open_about_window())

    def _on_enter_key(self, event: tk.Event) -> str | None:
        """Menjalankan Submit saat tombol Enter ditekan di luar kolom Text atau tombol Reset."""
        if event.widget is self.txt_alasan:
            return None
        if event.widget is self.btn_reset:
            self.reset_form()
            return "break"
        self.submit_form()
        return "break"

    def _on_checkbutton_toggle(self, index: int) -> None:
        """Menyinkronkan perubahan Checkbutton ke seleksi Listbox."""
        if self._syncing_kegiatan:
            return
        self._syncing_kegiatan = True
        try:
            if self.kegiatan_vars[index].get():
                self.listbox_kegiatan.selection_set(index)
            else:
                self.listbox_kegiatan.selection_clear(index)
            self._update_kegiatan_counter()
        finally:
            self._syncing_kegiatan = False

    def _on_listbox_select(self, _event: tk.Event) -> None:
        """Menyinkronkan pilihan Listbox ke status Checkbutton."""
        if self._syncing_kegiatan:
            return
        self._syncing_kegiatan = True
        try:
            selected_indices = set(self.listbox_kegiatan.curselection())
            for idx, var in enumerate(self.kegiatan_vars):
                var.set(idx in selected_indices)
            self._update_kegiatan_counter()
        finally:
            self._syncing_kegiatan = False

    def _update_kegiatan_counter(self) -> None:
        """Memperbarui label jumlah kegiatan yang dipilih."""
        count = sum(1 for var in self.kegiatan_vars if var.get())
        self.var_status_kegiatan.set(f"Dipilih: {count} kegiatan")

    def _set_summary_text(self, content: str) -> None:
        """Mengisi teks pada area ringkasan pendaftaran secara aman."""
        self.txt_summary.configure(state="normal")
        self.txt_summary.delete("1.0", tk.END)
        self.txt_summary.insert("1.0", content)
        self.txt_summary.configure(state="disabled")

    def _reset_summary_placeholder(self) -> None:
        """Menampilkan teks awal pada area ringkasan sebelum form dikirim."""
        placeholder = (
            "Belum ada data pendaftaran yang dikirim.\n\n"
            "Petunjuk pengisian:\n"
            "1. Isi Nama Lengkap (wajib).\n"
            "2. Pilih Program Studi dan Jenis Kelamin.\n"
            "3. Centang kegiatan atau pilih pada Listbox.\n"
            "4. Tuliskan alasan mengikuti kegiatan.\n"
            "5. Tekan tombol Submit atau tombol Enter."
        )
        self._set_summary_text(placeholder)

    def submit_form(self) -> None:
        """Memvalidasi input dan menampilkan ringkasan pendaftaran."""
        nama = self.var_nama.get().strip()
        if not nama:
            messagebox.showwarning(
                "Validasi Input",
                "Nama lengkap tidak boleh kosong!",
                parent=self.root,
            )
            self.entry_nama.focus_set()
            return

        prodi = self.var_prodi.get().strip()
        gender = self.var_gender.get().strip()
        kegiatan_terpilih = [
            nama_keg
            for nama_keg, var in zip(self.DAFTAR_KEGIATAN, self.kegiatan_vars)
            if var.get()
        ]
        if not kegiatan_terpilih:
            messagebox.showwarning(
                "Validasi Input",
                "Pilih minimal satu kegiatan mahasiswa.",
                parent=self.root,
            )
            self.listbox_kegiatan.focus_set()
            return

        alasan = self.txt_alasan.get("1.0", tk.END).strip()
        if not alasan:
            alasan = "-"

        daftar_kegiatan_text = "\n".join(
            f"  {i}. {item}" for i, item in enumerate(kegiatan_terpilih, start=1)
        )
        ringkasan = (
            "=== DATA PENDAFTARAN MAHASISWA ===\n\n"
            f"Nama Lengkap   : {nama}\n"
            f"Program Studi  : {prodi}\n"
            f"Jenis Kelamin  : {gender}\n"
            f"Jumlah Kegiatan: {len(kegiatan_terpilih)}\n\n"
            "Kegiatan Dipilih:\n"
            f"{daftar_kegiatan_text}\n\n"
            "Alasan Mengikuti:\n"
            f"{alasan}\n"
        )
        self._set_summary_text(ringkasan)

        messagebox.showinfo(
            "Pendaftaran Berhasil",
            f"Data pendaftaran atas nama '{nama}' berhasil disimpan dan ditampilkan pada ringkasan.",
            parent=self.root,
        )

    def reset_form(self) -> None:
        """Mengembalikan seluruh isian formulir dan ringkasan ke kondisi awal."""
        self.var_nama.set("")
        self.var_prodi.set(self.DAFTAR_PRODI[0])
        self.var_gender.set("Laki-laki")

        self._syncing_kegiatan = True
        try:
            for var in self.kegiatan_vars:
                var.set(False)
            self.listbox_kegiatan.selection_clear(0, tk.END)
            self._update_kegiatan_counter()
        finally:
            self._syncing_kegiatan = False

        self.txt_alasan.delete("1.0", tk.END)
        self._reset_summary_placeholder()
        self.entry_nama.focus_set()

        messagebox.showinfo(
            "Formulir Direset",
            "Seluruh data formulir telah dikembalikan ke kondisi awal.",
            parent=self.root,
        )

    def open_about_window(self) -> None:
        """Membuka jendela About menggunakan Toplevel."""
        if self.about_window is not None and self.about_window.winfo_exists():
            self.about_window.lift()
            self.about_window.focus_force()
            return

        about = tk.Toplevel(self.root)
        about.title("Tentang Aplikasi")
        about.configure(bg=self.BG_CARD)
        about.resizable(False, False)
        about.transient(self.root)
        about.grab_set()

        container = tk.Frame(about, bg=self.BG_CARD, padx=24, pady=20)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Aplikasi Pendaftaran Kegiatan Mahasiswa",
            bg=self.BG_CARD,
            fg=self.TEXT_PRIMARY,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Praktikum PBO - Sesi 11 (Advanced Widgets & Event Handling)",
            bg=self.BG_CARD,
            fg=self.ACCENT_PRIMARY,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(2, 12))

        info_text = (
            "Aplikasi desktop ini dibangun menggunakan Python Tkinter dan ttk "
            "untuk mendemonstrasikan penggunaan widget lanjutan (Combobox, "
            "Radiobutton, Checkbutton, Listbox, Text), menu bar, dialog "
            "Messagebox, jendela Toplevel, validasi input, serta event keyboard."
        )
        tk.Label(
            container,
            text=info_text,
            bg=self.BG_CARD,
            fg=self.TEXT_MUTED,
            font=("Segoe UI", 9),
            wraplength=360,
            justify="left",
        ).pack(anchor="w", pady=(0, 16))

        ttk.Button(
            container,
            text="Tutup",
            style="Primary.TButton",
            command=about.destroy,
        ).pack(anchor="e")

        about.bind("<Escape>", lambda _e: about.destroy())
        self._center_window(about, 420, 240)
        self.about_window = about

    def exit_app(self) -> None:
        """Menutup aplikasi dengan konfirmasi pengguna."""
        if messagebox.askyesno(
            "Konfirmasi Keluar",
            "Apakah Anda yakin ingin keluar dari aplikasi?",
            parent=self.root,
        ):
            self.root.destroy()

    @staticmethod
    def _center_window(win: tk.Tk | tk.Toplevel, width: int, height: int) -> None:
        """Memposisikan jendela di tengah layar."""
        win.update_idletasks()
        screen_w = win.winfo_screenwidth()
        screen_h = win.winfo_screenheight()
        pos_x = max((screen_w - width) // 2, 0)
        pos_y = max((screen_h - height) // 2, 0)
        win.geometry(f"{width}x{height}+{pos_x}+{pos_y}")


def main() -> None:
    root = tk.Tk()
    PendaftaranKegiatanApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
