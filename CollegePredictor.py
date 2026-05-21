import tkinter as tk
from tkinter import ttk, font
import tkinter.messagebox as msgbox

# ─────────────────────────────────────────────
#  JEE Mains College Predictor
#  Works on Windows, Mac, Linux
#  Just double-click to run!
# ─────────────────────────────────────────────

# ── COLLEGE DATA ─────────────────────────────
# Format: (opening_rank, closing_rank) for General category

NATIONAL_COLLEGES = [
    {"name": "NIT Trichy",         "city": "Trichy",      "state": "Tamil Nadu",    "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (1,3500),    "ECE": (3500,8000),   "ME": (8000,20000),   "CE": (15000,35000), "EE": (10000,22000)}},
    {"name": "NIT Warangal",       "city": "Warangal",    "state": "Telangana",     "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (1,4000),     "ECE": (4000,9000),   "ME": (9000,22000),   "CE": (18000,38000), "EE": (11000,24000)}},
    {"name": "NIT Surathkal",      "city": "Surathkal",   "state": "Karnataka",     "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (1,5000),     "ECE": (5000,11000),  "ME": (11000,26000),  "CE": (20000,42000), "EE": (13000,27000)}},
    {"name": "NIT Calicut",        "city": "Calicut",     "state": "Kerala",        "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (2000,7000),  "ECE": (7000,15000),  "ME": (14000,30000),  "CE": (22000,46000), "EE": (15000,32000)}},
    {"name": "MNNIT Allahabad",    "city": "Allahabad",   "state": "Uttar Pradesh", "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (3000,9000),  "ECE": (9000,18000),  "ME": (18000,36000),  "CE": (28000,55000), "EE": (20000,38000), "IT": (6000,14000)}},
    {"name": "NIT Rourkela",       "city": "Rourkela",    "state": "Odisha",        "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (2000,8000),  "ECE": (8000,18000),  "ME": (16000,35000),  "CE": (25000,50000), "EE": (18000,35000), "CH": (30000,60000)}},
    {"name": "MNIT Jaipur",        "city": "Jaipur",      "state": "Rajasthan",     "type": "NIT",  "tier": 1, "region": "national", "branches": {"CSE": (3000,10000), "ECE": (10000,20000), "ME": (20000,40000),  "CE": (30000,58000), "EE": (22000,42000)}},
    {"name": "VNIT Nagpur",        "city": "Nagpur",      "state": "Maharashtra",   "type": "NIT",  "tier": 2, "region": "national", "branches": {"CSE": (4000,11000), "ECE": (11000,22000), "ME": (22000,44000),  "CE": (32000,62000), "EE": (24000,46000), "CH": (35000,65000)}},
    {"name": "NIT Kurukshetra",    "city": "Kurukshetra", "state": "Haryana",       "type": "NIT",  "tier": 2, "region": "national", "branches": {"CSE": (5000,13000), "ECE": (13000,26000), "ME": (25000,50000),  "CE": (35000,68000), "EE": (28000,52000), "IT": (10000,20000)}},
    {"name": "MANIT Bhopal",       "city": "Bhopal",      "state": "Madhya Pradesh","type": "NIT",  "tier": 2, "region": "national", "branches": {"CSE": (6000,15000), "ECE": (15000,28000), "ME": (28000,55000),  "CE": (38000,72000), "EE": (30000,58000)}},
    {"name": "SVNIT Surat",        "city": "Surat",       "state": "Gujarat",       "type": "NIT",  "tier": 2, "region": "national", "branches": {"CSE": (6000,16000), "ECE": (16000,30000), "ME": (30000,58000),  "CE": (40000,75000), "EE": (32000,60000), "CH": (40000,72000)}},
    {"name": "NIT Durgapur",       "city": "Durgapur",    "state": "West Bengal",   "type": "NIT",  "tier": 2, "region": "national", "branches": {"CSE": (7000,18000), "ECE": (18000,34000), "ME": (34000,65000),  "CE": (45000,80000), "EE": (36000,65000)}},
    {"name": "NIT Silchar",        "city": "Silchar",     "state": "Assam",         "type": "NIT",  "tier": 3, "region": "national", "branches": {"CSE": (12000,28000),"ECE": (28000,52000), "ME": (50000,90000),  "CE": (65000,110000),"EE": (55000,95000)}},
    {"name": "NIT Patna",          "city": "Patna",       "state": "Bihar",         "type": "NIT",  "tier": 3, "region": "national", "branches": {"CSE": (15000,32000),"ECE": (32000,60000), "ME": (58000,100000), "CE": (75000,130000),"EE": (65000,110000)}},
    {"name": "NIT Agartala",       "city": "Agartala",    "state": "Tripura",       "type": "NIT",  "tier": 3, "region": "national", "branches": {"CSE": (20000,45000),"ECE": (45000,80000), "ME": (75000,130000), "CE": (90000,150000),"EE": (85000,140000)}},
    {"name": "IIIT Hyderabad",     "city": "Hyderabad",   "state": "Telangana",     "type": "IIIT", "tier": 1, "region": "national", "branches": {"CSE": (1,2000),     "ECE": (2000,5000)}},
    {"name": "IIIT Allahabad",     "city": "Allahabad",   "state": "Uttar Pradesh", "type": "IIIT", "tier": 1, "region": "national", "branches": {"IT":  (1,5000),     "ECE": (5000,12000)}},
    {"name": "IIIT Delhi",         "city": "Delhi",       "state": "Delhi",         "type": "IIIT", "tier": 1, "region": "national", "branches": {"CSE": (1,4000),     "ECE": (4000,9000)}},
    {"name": "IIIT Bangalore",     "city": "Bangalore",   "state": "Karnataka",     "type": "IIIT", "tier": 1, "region": "national", "branches": {"CSE": (2000,8000),  "ECE": (8000,16000)}},
    {"name": "DTU Delhi",          "city": "Delhi",       "state": "Delhi",         "type": "GFTI", "tier": 1, "region": "national", "branches": {"CSE": (1000,6000),  "ECE": (6000,15000),  "ME": (15000,35000),  "EE": (18000,38000), "CE": (30000,60000)}},
    {"name": "NSUT Delhi",         "city": "Delhi",       "state": "Delhi",         "type": "GFTI", "tier": 1, "region": "national", "branches": {"CSE": (2000,8000),  "ECE": (8000,18000),  "IT": (5000,12000),   "EE": (20000,42000)}},
    {"name": "BIT Mesra",          "city": "Ranchi",      "state": "Jharkhand",     "type": "GFTI", "tier": 2, "region": "national", "branches": {"CSE": (10000,25000),"ECE": (25000,50000), "ME": (48000,88000),  "CE": (65000,110000),"EE": (55000,95000), "CH": (60000,100000)}},
    {"name": "PEC Chandigarh",     "city": "Chandigarh",  "state": "Punjab",        "type": "GFTI", "tier": 2, "region": "national", "branches": {"CSE": (8000,20000), "ECE": (20000,40000), "ME": (38000,70000),  "CE": (55000,95000), "EE": (40000,72000)}},
    {"name": "Thapar University",  "city": "Patiala",     "state": "Punjab",        "type": "GFTI", "tier": 2, "region": "national", "branches": {"CSE": (5000,18000), "ECE": (18000,38000), "ME": (36000,68000),  "CE": (55000,95000), "EE": (40000,72000)}},
]

MAHARASHTRA_COLLEGES = [
    {"name": "COEP Pune",          "city": "Pune",    "state": "Maharashtra", "type": "Autonomous",    "tier": 1, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (1,8000),     "IT": (2000,12000),  "ECE": (8000,20000),  "ME": (12000,28000), "CE": (18000,38000),  "Inst": (15000,32000)}},
    {"name": "VJTI Mumbai",        "city": "Mumbai",  "state": "Maharashtra", "type": "Autonomous",    "tier": 1, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (1,9000),     "IT": (3000,14000),  "ECE": (9000,22000),  "ME": (14000,30000), "CE": (20000,42000),  "EE": (18000,36000)}},
    {"name": "ICT Mumbai",         "city": "Mumbai",  "state": "Maharashtra", "type": "Autonomous",    "tier": 1, "region": "maharashtra", "domicile": False, "branches": {"CH": (5000,20000),  "CSE": (8000,22000)}},
    {"name": "GCOE Pune",          "city": "Pune",    "state": "Maharashtra", "type": "Government",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (10000,25000),"ECE": (22000,45000),"ME": (38000,70000),  "CE": (50000,88000), "EE": (42000,75000)}},
    {"name": "Walchand Sangli",    "city": "Sangli",  "state": "Maharashtra", "type": "Autonomous",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (8000,22000), "ECE": (20000,42000),"ME": (35000,65000),  "CE": (45000,80000), "EE": (38000,68000)}},
    {"name": "SPCE Mumbai",        "city": "Mumbai",  "state": "Maharashtra", "type": "Govt Aided",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (12000,30000),"ECE": (28000,55000),"ME": (50000,90000),  "CE": (65000,108000),"EE": (55000,92000)}},
    {"name": "PICT Pune",          "city": "Pune",    "state": "Maharashtra", "type": "Autonomous",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (10000,28000),"IT": (14000,35000), "ECE": (30000,58000)}},
    {"name": "MIT-COE Pune",       "city": "Pune",    "state": "Maharashtra", "type": "Autonomous",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (12000,32000),"IT": (16000,38000), "ECE": (32000,62000), "ME": (55000,95000), "CE": (70000,115000)}},
    {"name": "RCOEM Nagpur",       "city": "Nagpur",  "state": "Maharashtra", "type": "Autonomous",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (14000,35000),"ECE": (35000,65000),"ME": (60000,100000), "CE": (80000,130000),"EE": (65000,108000)}},
    {"name": "GCOE Nagpur",        "city": "Nagpur",  "state": "Maharashtra", "type": "Government",    "tier": 2, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (18000,40000),"ECE": (38000,68000),"ME": (62000,105000), "CE": (80000,130000),"EE": (68000,112000)}},
    {"name": "VIT Pune",           "city": "Pune",    "state": "Maharashtra", "type": "Pvt Aided",     "tier": 3, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (22000,52000),"IT": (28000,60000), "ECE": (50000,88000), "ME": (80000,135000),"CE": (100000,162000)}},
    {"name": "Sinhgad COE Pune",   "city": "Pune",    "state": "Maharashtra", "type": "Private",       "tier": 3, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (28000,65000),"ECE": (60000,105000),"ME": (95000,158000), "CE": (115000,180000),"EE": (100000,165000)}},
    {"name": "YCCE Nagpur",        "city": "Nagpur",  "state": "Maharashtra", "type": "Autonomous",    "tier": 3, "region": "maharashtra", "domicile": True,  "branches": {"CSE": (20000,48000),"ECE": (45000,80000),"ME": (75000,125000), "CE": (95000,155000),"EE": (80000,135000)}},
]

ALL_COLLEGES = NATIONAL_COLLEGES + MAHARASHTRA_COLLEGES

CATEGORY_MULTIPLIERS = {
    "General (UR)": 1.0,
    "OBC-NCL":      1.6,
    "EWS":          1.2,
    "SC":           3.5,
    "ST":           7.0,
}

BRANCHES = ["All Branches", "CSE", "ECE", "ME", "CE", "EE", "IT", "CH", "Inst"]


# ── PREDICTION LOGIC ─────────────────────────
def get_chance(rank, low, high):
    if rank <= low + (high - low) * 0.5:
        return "HIGH"
    elif rank <= high:
        return "MODERATE"
    elif rank <= high * 1.2:
        return "LOW"
    return None

def predict(rank, category, branch, is_mh_domicile):
    mult = CATEGORY_MULTIPLIERS.get(category, 1.0)
    results = []
    for college in ALL_COLLEGES:
        if college["region"] == "maharashtra" and college.get("domicile") and not is_mh_domicile:
            continue
        branches_to_check = (
            list(college["branches"].keys())
            if branch == "All Branches"
            else [branch]
        )
        for br in branches_to_check:
            if br not in college["branches"]:
                continue
            raw_low, raw_high = college["branches"][br]
            adj_low  = int(raw_low  * mult)
            adj_high = int(raw_high * mult)
            chance = get_chance(rank, adj_low, adj_high)
            if chance:
                results.append({
                    "college":  college,
                    "branch":   br,
                    "cutoff_low":  adj_low,
                    "cutoff_high": adj_high,
                    "chance":   chance,
                })
    order = {"HIGH": 0, "MODERATE": 1, "LOW": 2}
    results.sort(key=lambda x: (order[x["chance"]], x["college"]["tier"]))
    return results


# ── GUI ───────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("JEE Mains College Predictor")
        self.geometry("900x680")
        self.minsize(750, 550)
        self.configure(bg="#F5F6FA")
        self.resizable(True, True)

        # ── Colours
        self.BG       = "#F5F6FA"
        self.SURFACE  = "#FFFFFF"
        self.PRIMARY  = "#1a1a2e"
        self.ACCENT   = "#4361EE"
        self.BORDER   = "#E0E0E0"
        self.TXT1     = "#1a1a2e"
        self.TXT2     = "#555770"
        self.TXT3     = "#8888a0"

        self.CHANCE_COLORS = {
            "HIGH":     ("#2d6a4f", "#d8f3dc"),
            "MODERATE": ("#7d4e00", "#fff3cd"),
            "LOW":      ("#9b2226", "#ffe5e5"),
        }

        self._build_ui()

    # ── Build UI ──────────────────────────────
    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=self.PRIMARY, pady=14)
        hdr.pack(fill="x")
        tk.Label(hdr, text="JEE Mains College Predictor",
                 font=("Segoe UI", 18, "bold"),
                 bg=self.PRIMARY, fg="white").pack()
        tk.Label(hdr, text="NITs  ·  IIITs  ·  GFTIs  ·  Maharashtra Colleges",
                 font=("Segoe UI", 10),
                 bg=self.PRIMARY, fg="#aab4e8").pack()

        # Input panel
        inp = tk.Frame(self, bg=self.SURFACE, pady=16, padx=20,
                       relief="flat", bd=0,
                       highlightthickness=1, highlightbackground=self.BORDER)
        inp.pack(fill="x", padx=16, pady=(14, 0))

        row1 = tk.Frame(inp, bg=self.SURFACE)
        row1.pack(fill="x")

        # Rank
        f1 = tk.Frame(row1, bg=self.SURFACE)
        f1.pack(side="left", fill="x", expand=True, padx=(0, 12))
        tk.Label(f1, text="JEE Mains Rank (CRL)", font=("Segoe UI", 9),
                 bg=self.SURFACE, fg=self.TXT2).pack(anchor="w")
        self.rank_var = tk.StringVar()
        tk.Entry(f1, textvariable=self.rank_var, font=("Segoe UI", 13),
                 relief="solid", bd=1, fg=self.TXT1).pack(fill="x", ipady=6, pady=(4,0))

        # Category
        f2 = tk.Frame(row1, bg=self.SURFACE)
        f2.pack(side="left", fill="x", expand=True, padx=(0, 12))
        tk.Label(f2, text="Category", font=("Segoe UI", 9),
                 bg=self.SURFACE, fg=self.TXT2).pack(anchor="w")
        self.cat_var = tk.StringVar(value="General (UR)")
        ttk.Combobox(f2, textvariable=self.cat_var,
                     values=list(CATEGORY_MULTIPLIERS.keys()),
                     state="readonly", font=("Segoe UI", 11)).pack(fill="x", pady=(4,0))

        # Branch
        f3 = tk.Frame(row1, bg=self.SURFACE)
        f3.pack(side="left", fill="x", expand=True, padx=(0, 12))
        tk.Label(f3, text="Branch", font=("Segoe UI", 9),
                 bg=self.SURFACE, fg=self.TXT2).pack(anchor="w")
        self.branch_var = tk.StringVar(value="All Branches")
        ttk.Combobox(f3, textvariable=self.branch_var,
                     values=BRANCHES,
                     state="readonly", font=("Segoe UI", 11)).pack(fill="x", pady=(4,0))

        # Domicile
        f4 = tk.Frame(row1, bg=self.SURFACE)
        f4.pack(side="left", fill="x", expand=True)
        tk.Label(f4, text="Maharashtra Domicile?", font=("Segoe UI", 9),
                 bg=self.SURFACE, fg=self.TXT2).pack(anchor="w")
        self.dom_var = tk.StringVar(value="Yes")
        ttk.Combobox(f4, textvariable=self.dom_var,
                     values=["Yes", "No"],
                     state="readonly", font=("Segoe UI", 11)).pack(fill="x", pady=(4,0))

        # Predict button
        tk.Button(inp, text="  Predict Colleges  →  ",
                  font=("Segoe UI", 12, "bold"),
                  bg=self.PRIMARY, fg="white",
                  relief="flat", cursor="hand2",
                  activebackground=self.ACCENT, activeforeground="white",
                  command=self._run_predict,
                  pady=9).pack(fill="x", pady=(14, 2))

        # Filter row
        filter_frame = tk.Frame(self, bg=self.BG)
        filter_frame.pack(fill="x", padx=16, pady=(10, 0))

        tk.Label(filter_frame, text="Filter:", font=("Segoe UI", 9),
                 bg=self.BG, fg=self.TXT2).pack(side="left", padx=(0, 8))

        self.filter_var = tk.StringVar(value="All")
        for label in ["All", "High", "Moderate", "Low", "Maharashtra", "National"]:
            tk.Radiobutton(filter_frame, text=label,
                           variable=self.filter_var, value=label,
                           bg=self.BG, fg=self.TXT1,
                           font=("Segoe UI", 9),
                           activebackground=self.BG,
                           selectcolor=self.BG,
                           command=self._apply_filter).pack(side="left", padx=4)

        # Status bar
        self.status_var = tk.StringVar(value="Enter your rank and click Predict")
        tk.Label(self, textvariable=self.status_var,
                 font=("Segoe UI", 9), bg=self.BG, fg=self.TXT3).pack(anchor="w", padx=16)

        # Results area
        results_outer = tk.Frame(self, bg=self.BG)
        results_outer.pack(fill="both", expand=True, padx=16, pady=(4, 12))

        self.canvas = tk.Canvas(results_outer, bg=self.BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(results_outer, orient="vertical",
                                  command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.BG)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self._all_results = []

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # ── Predict ───────────────────────────────
    def _run_predict(self):
        raw = self.rank_var.get().strip()
        if not raw.isdigit() or int(raw) < 1:
            msgbox.showerror("Invalid Rank", "Please enter a valid rank number (e.g. 25000)")
            return
        rank      = int(raw)
        category  = self.cat_var.get()
        branch    = self.branch_var.get()
        is_dom    = self.dom_var.get() == "Yes"

        self._all_results = predict(rank, category, branch, is_dom)
        self.filter_var.set("All")
        self._apply_filter()

    def _apply_filter(self):
        f = self.filter_var.get()
        chance_map = {"High": "HIGH", "Moderate": "MODERATE", "Low": "LOW"}

        if f == "All":
            filtered = self._all_results
        elif f in chance_map:
            filtered = [r for r in self._all_results if r["chance"] == chance_map[f]]
        elif f == "Maharashtra":
            filtered = [r for r in self._all_results if r["college"]["region"] == "maharashtra"]
        elif f == "National":
            filtered = [r for r in self._all_results if r["college"]["region"] == "national"]
        else:
            filtered = self._all_results

        self._render_results(filtered)

    # ── Render cards ──────────────────────────
    def _render_results(self, results):
        # Clear
        for w in self.scrollable_frame.winfo_children():
            w.destroy()

        if not self._all_results:
            return

        self.status_var.set(
            f"Showing {len(results)} college{'s' if len(results) != 1 else ''}  "
            f"(total found: {len(self._all_results)})"
        )

        if not results:
            tk.Label(self.scrollable_frame,
                     text="No colleges match this filter. Try 'All'.",
                     font=("Segoe UI", 11), bg=self.BG, fg=self.TXT2,
                     pady=30).pack()
            return

        for item in results:
            self._make_card(item)

    def _make_card(self, item):
        college    = item["college"]
        branch     = item["branch"]
        chance     = item["chance"]
        cut_lo     = item["cutoff_low"]
        cut_hi     = item["cutoff_high"]
        fg_c, bg_c = self.CHANCE_COLORS[chance]

        card = tk.Frame(self.scrollable_frame,
                        bg=self.SURFACE,
                        relief="flat",
                        highlightthickness=1,
                        highlightbackground=self.BORDER)
        card.pack(fill="x", pady=4)

        inner = tk.Frame(card, bg=self.SURFACE, padx=14, pady=10)
        inner.pack(fill="x")

        # Top row: chance badge + MH badge
        top = tk.Frame(inner, bg=self.SURFACE)
        top.pack(fill="x", anchor="w")

        tk.Label(top, text=f"  {chance}  ",
                 font=("Segoe UI", 9, "bold"),
                 bg=bg_c, fg=fg_c,
                 relief="flat", padx=4, pady=3).pack(side="left")

        if college["region"] == "maharashtra":
            tk.Label(top, text="  Maharashtra  ",
                     font=("Segoe UI", 9, "bold"),
                     bg="#E6F1FB", fg="#185FA5",
                     relief="flat", padx=4, pady=3).pack(side="left", padx=(6, 0))

        # College name
        tk.Label(inner, text=college["name"],
                 font=("Segoe UI", 13, "bold"),
                 bg=self.SURFACE, fg=self.TXT1,
                 anchor="w").pack(fill="x", pady=(6, 1))

        # Branch · City, State
        tk.Label(inner,
                 text=f"{branch}  ·  {college['city']}, {college['state']}",
                 font=("Segoe UI", 10),
                 bg=self.SURFACE, fg=self.TXT2,
                 anchor="w").pack(fill="x")

        # Tags row
        tags = tk.Frame(inner, bg=self.SURFACE)
        tags.pack(fill="x", pady=(6, 4))
        for tag_text in [college["type"], f"Tier {college['tier']}"]:
            tk.Label(tags, text=f" {tag_text} ",
                     font=("Segoe UI", 8),
                     bg=self.BG, fg=self.TXT2,
                     relief="flat", padx=4, pady=2,
                     highlightthickness=1,
                     highlightbackground=self.BORDER).pack(side="left", padx=(0, 6))

        # Cutoff range
        tk.Label(inner,
                 text=f"Approx cutoff (your category):  {cut_lo:,}  –  {cut_hi:,}  rank",
                 font=("Segoe UI", 9),
                 bg=self.SURFACE, fg=self.TXT3,
                 anchor="w").pack(fill="x")

        # Thin bottom line
        tk.Frame(card, bg=self.BORDER, height=1).pack(fill="x")


# ── MAIN ──────────────────────────────────────
if __name__ == "__main__":
    app = App()
    app.mainloop()
