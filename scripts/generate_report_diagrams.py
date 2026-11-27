"""
Generate the architecture, design and flow diagrams for the SynCura mini-project report.
Writes 300-dpi PNGs to REPORT/assets/, which scripts/build_full_project_report.py embeds.
"""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(ROOT, "REPORT", "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

NAVY = "#1B365D"
TEAL = "#028090"
BORDER_COL = "#64748B"
TEXT_DARK = "#0F172A"
RED_ALERT = "#DC2626"
GREEN_OK = "#059669"
LIFELINE = "#94A3B8"

FILL_BLUE = "#EFF6FF"
FILL_GREY = "#F8FAFC"
FILL_GREEN = "#F0FDF4"
FILL_AMBER = "#FFFBEB"
FILL_RED = "#FEF2F2"
FILL_PURPLE = "#FAF5FF"

plt.rcParams["font.family"] = "DejaVu Sans"

# Diagrams are drawn on ~10-11 inch canvases and printed ~6 inches wide, so every
# font is multiplied by FS to keep printed text around 7 pt.
FS = 1.0


def set_scale(value):
    global FS
    FS = value


def canvas(width, height):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def save_fig(fig, filename):
    path = os.path.join(ASSETS_DIR, filename)
    fig.savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.12, facecolor="white")
    plt.close(fig)
    print(f"Generated {filename}")


def box(ax, x, y, w, h, fc, ec, lw=1.6, rounded=False):
    if rounded:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14",
                               facecolor=fc, edgecolor=ec, linewidth=lw)
    else:
        patch = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(patch)
    return patch


def arrow(ax, start, end, color=NAVY, lw=1.6, style="-|>"):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=14))


def polyline_arrow(ax, points, color=NAVY, lw=1.6):
    xs, ys = zip(*points[:-1])
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="butt")
    arrow(ax, points[-2], points[-1], color=color, lw=lw)


def label(ax, x, y, text, size=9, ha="center", va="center", color=TEXT_DARK, bold=False, bg=False, **kw):
    bbox = dict(boxstyle="square,pad=0.15", facecolor="white", edgecolor="none") if bg else None
    ax.text(x, y, text, ha=ha, va=va, fontsize=size * FS, color=color,
            fontweight="bold" if bold else "normal", bbox=bbox, linespacing=1.35, **kw)


# Figure 1.1 - functional overview of the three modules
def draw_fig1_1():
    set_scale(1.3)
    fig, ax = canvas(10.4, 4.9)
    top, h = 4.7, 4.5
    panels = [
        (0.1, 2.75, FILL_GREEN, GREEN_OK, "User Module\n(ICU Clinicians)",
         ["Live Bed Board", "Real-Time Risk Score", "Vital Sign Sparklines",
          "SHAP Waterfall Plot", "Escalating Siren Alert", "Alarm Acknowledgment"]),
        (3.45, 3.5, FILL_BLUE, NAVY, "SynCura\nCore Engine",
         ["Sliding Window Buffer (90-min)", "Imputation & Normalization",
          "Ensemble Attention-LSTM", "SHAP Explainability Engine", "Two-Stage Persistence Filter"]),
        (7.55, 2.75, FILL_RED, RED_ALERT, "Admin / Research\nModule",
         ["Telemetry Simulation", "Scenario Injection", "Model Threshold Config",
          "Benchmark Logging", "Database Audit Logs", "System Diagnostics"]),
    ]
    for x, w, fc, ec, title, items in panels:
        box(ax, x, top - h, w, h, fc, ec, lw=2, rounded=True)
        label(ax, x + w / 2, top - 0.55, title, size=11.5, bold=True, color=ec)
        ax.plot([x + 0.2, x + w - 0.2], [top - 1.1, top - 1.1], color=ec, lw=1)
        for i, item in enumerate(items):
            label(ax, x + 0.18, top - 1.5 - i * 0.5, f"• {item}", size=9.3, ha="left")
    mid = top - h / 2
    arrow(ax, (2.85, mid), (3.45, mid), style="<|-|>", lw=2)
    arrow(ax, (6.95, mid), (7.55, mid), style="<|-|>", lw=2)
    save_fig(fig, "fig1_1_overview_modules.png")


# Figure 3.1 - five-layer system architecture
def draw_fig3_1():
    set_scale(1.38)
    fig, ax = canvas(11, 8.3)
    layers = [
        ("Layer 1: Telemetry Data Ingestion", FILL_BLUE, NAVY,
         "Bedside Monitors (HR, RR, Temp, SysBP, DiasBP, SpO2)  +  Laboratory Results\n"
         "(GCS, BUN, Creatinine, WBC, Platelets, Glucose)"),
        ("Layer 2: Preprocessing & Ring Buffer", FILL_GREY, "#475569",
         "90-Minute Rolling Window (18 timesteps @ 5-min intervals)\n"
         "Forward-Fill & Median Imputation  |  Z-Score Normalization"),
        ("Layer 3: Ensemble Deep Learning Engine", FILL_GREEN, "#065F46",
         "Triple Model Ensemble: Model s48 (Hidden 96) + Model c93 (Hidden 96)\n"
         "+ Model s45 (PhysioNet 2019 Warm-start)  |  Logit-Averaged Inference (AUROC = 0.840)"),
        ("Layer 4: Explainability & Alarm Verification", FILL_AMBER, "#92400E",
         "Temporal Self-Attention (Timestep Salience) + KernelSHAP (Feature Contribution)\n"
         "Two-Stage Persistence Filter (2 Consecutive Triggers → 76.4% Fewer False Alarms)"),
        ("Layer 5: Presentation & Clinical Dashboard", FILL_PURPLE, "#581C87",
         "FastAPI Gateway (REST + WebSockets) → React 19 Client Dashboard\n"
         "Live Multi-Bed Ward Grid  |  Dual-Tier Audio Siren  |  SHAP Waterfall Visualizer"),
    ]
    h, gap, x, w = 1.32, 0.38, 0.1, 10.8
    for i, (title, fc, ec, body) in enumerate(layers):
        y = 8.2 - i * (h + gap) - h
        box(ax, x, y, w, h, fc, ec, lw=1.8, rounded=True)
        label(ax, x + w / 2, y + h - 0.32, title, size=11, bold=True, color=ec)
        label(ax, x + w / 2, y + 0.45, body, size=8.4)
        if i < len(layers) - 1:
            arrow(ax, (x + w / 2, y), (x + w / 2, y - gap), lw=2)
    save_fig(fig, "fig3_1_system_architecture.png")


# Figure 3.2 - DFD level 0 context diagram
def draw_fig3_2():
    set_scale(1.32)
    fig, ax = canvas(10.6, 5.4)
    cx, cy, r = 5.3, 4.0, 1.25
    ax.add_patch(Circle((cx, cy), r, facecolor=FILL_BLUE, edgecolor=TEAL, linewidth=2.5))
    label(ax, cx, cy + 0.3, "0.0\nSynCura System", size=11.5, bold=True, color=NAVY)
    label(ax, cx, cy - 0.5, "(Real-Time ICU\nRisk Scoring)", size=8.5)

    box(ax, 0.05, cy - 0.7, 2.25, 1.4, "#F1F5F9", NAVY, lw=2)
    label(ax, 1.175, cy, "ICU Bedside\nSensors & Labs", size=10, bold=True, color=NAVY)
    box(ax, 8.3, cy - 0.7, 2.25, 1.4, "#F1F5F9", NAVY, lw=2)
    label(ax, 9.425, cy, "ICU Clinician /\nIntensivist", size=10, bold=True, color=NAVY)

    def edge_x(dy, side):
        return cx + side * math.sqrt(r * r - dy * dy)

    arrow(ax, (2.3, cy), (edge_x(0, -1), cy))
    label(ax, (2.3 + edge_x(0, -1)) / 2, cy + 0.12, "Raw Vitals & Labs\n(Every 5 min)", size=8, va="bottom")

    arrow(ax, (edge_x(0.4, 1), cy + 0.4), (8.3, cy + 0.4))
    label(ax, (edge_x(0.4, 1) + 8.3) / 2, cy + 0.52, "Risk Score (0-100),\nSHAP Alerts & Audio", size=8, va="bottom")
    arrow(ax, (8.3, cy - 0.4), (edge_x(-0.4, 1), cy - 0.4), color=RED_ALERT)
    label(ax, (edge_x(-0.4, 1) + 8.3) / 2, cy - 0.52, "Alarm Acknowledge /\nThreshold Controls", size=8, va="top")

    db_x, db_y, db_w, db_h = 3.55, 0.1, 3.5, 1.05
    box(ax, db_x, db_y, db_w, db_h, FILL_AMBER, "#B45309", lw=1.8)
    ax.plot([db_x + 0.35, db_x + 0.35], [db_y, db_y + db_h], color="#B45309", lw=1.4)
    label(ax, cx + 0.15, db_y + db_h / 2, "D1: Vitals & Prediction Store\n(vitals.db / Cache)",
          size=9, bold=True, color="#92400E")
    for dx, down in ((-0.45, True), (0.45, False)):
        x = cx + dx
        y_circle = cy - math.sqrt(r * r - dx * dx)
        if down:
            arrow(ax, (x, y_circle), (x, db_y + db_h))
        else:
            arrow(ax, (x, db_y + db_h), (x, y_circle))
    label(ax, cx - 0.6, 1.95, "Log Vitals &\nPredictions", size=8, ha="right")
    label(ax, cx + 0.6, 1.95, "Read 90-min\nWindow", size=8, ha="left")
    save_fig(fig, "fig3_2_context_flow_diagram.png")


def stick_actor(ax, x, y, name):
    ax.add_patch(Circle((x, y + 0.62), 0.17, facecolor="white", edgecolor=NAVY, linewidth=1.8))
    ax.plot([x, x], [y + 0.45, y - 0.05], color=NAVY, lw=1.8)
    ax.plot([x - 0.3, x + 0.3], [y + 0.28, y + 0.28], color=NAVY, lw=1.8)
    ax.plot([x, x - 0.25], [y - 0.05, y - 0.45], color=NAVY, lw=1.8)
    ax.plot([x, x + 0.25], [y - 0.05, y - 0.45], color=NAVY, lw=1.8)
    label(ax, x, y - 0.62, name, size=9.2, bold=True, color=NAVY, va="top")


# Figure 3.3 - UML use case diagram
def draw_fig3_3():
    set_scale(1.32)
    fig, ax = canvas(10.6, 7.4)
    sx, sy, sw, sh = 2.45, 0.1, 5.7, 7.2
    box(ax, sx, sy, sw, sh, "#FAFAFA", NAVY, lw=2, rounded=True)
    label(ax, sx + sw / 2, sy + sh - 0.35, "SynCura ICU Monitoring System", size=12, bold=True, color=NAVY)

    ucx, uw, uh = sx + sw / 2, 5.1, 0.92
    use_cases = [
        "UC1: Stream Real-Time ICU Vitals",
        "UC2: View Multi-Bed Risk Grid",
        "UC3: Inspect Attention &\nSHAP Breakdown",
        "UC4: Acknowledge / Silence\nCritical Alarm",
        "UC5: Simulate Clinical\nDeterioration Scenarios",
        "UC6: Configure Persistence Thresholds",
    ]
    ys = [6.05 - i * 1.08 for i in range(len(use_cases))]
    for text, y in zip(use_cases, ys):
        ax.add_patch(Ellipse((ucx, y), uw, uh, facecolor=FILL_BLUE, edgecolor=TEAL, linewidth=1.5))
        label(ax, ucx, y, text, size=8.8, bold=True)

    clin = (1.1, 4.0)
    stick_actor(ax, *clin, "ICU Clinician /\nNurse")
    for y in ys[:4]:
        ax.plot([clin[0] + 0.35, ucx - uw / 2], [clin[1] + 0.28, y], color=NAVY, lw=1.4)

    admin = (9.45, 1.3)
    stick_actor(ax, *admin, "System Admin /\nResearcher")
    for y in ys[4:]:
        ax.plot([admin[0] - 0.35, ucx + uw / 2], [admin[1] + 0.28, y], color=NAVY, lw=1.4)
    save_fig(fig, "fig3_3_use_case_diagram.png")


# Figure 3.4 - UML sequence diagram
def draw_fig3_4():
    set_scale(1.38)
    fig, ax = canvas(11.6, 8.0)
    names = ["Bedside\nMonitor", "FastAPI\nStreamer", "Window\nPreprocessor",
             "Ensemble\nModel", "SHAP\nExplainer", "React\nDashboard"]
    xs = [0.9 + i * 1.96 for i in range(len(names))]
    top, bw, bh, bottom = 7.9, 1.75, 0.85, 0.1
    for name, x in zip(names, xs):
        box(ax, x - bw / 2, top - bh, bw, bh, FILL_BLUE, NAVY, lw=1.6)
        label(ax, x, top - bh / 2, name, size=8.4, bold=True, color=NAVY)
        ax.plot([x, x], [bottom, top - bh], color=LIFELINE, linestyle="--", lw=1.2, zorder=0)

    lx = dict(zip(range(6), xs))
    messages = [
        (0, 1, "1: Push 5-min Vitals Packet (POST)"),
        (1, 2, "2: Append & Extract 90-min Window"),
        (2, 2, "3: Forward-Fill & Normalize (Z-Score)"),
        (2, 3, "4: Pass Tensor (Batch, 18, 12)"),
        (3, 3, "5: BiLSTM + Attention + Ensemble Logits"),
        (3, 4, "6: Trigger SHAP Kernel on Top Activations"),
        (4, 1, "7: Return Risk Score + Attributions"),
        (1, 5, "8: Broadcast WebSocket (Risk, SHAP, Cues)"),
    ]
    y = top - bh - 0.6
    for a, b, text in messages:
        if a == b:
            x = lx[a]
            ax.plot([x, x + 0.45, x + 0.45], [y, y, y - 0.35], color=TEAL, lw=1.5)
            arrow(ax, (x + 0.45, y - 0.35), (x, y - 0.35), color=TEAL, lw=1.5)
            label(ax, x + 0.55, y - 0.17, text, size=7.8, ha="left", bg=True)
            y -= 0.9
        else:
            arrow(ax, (lx[a], y), (lx[b], y), lw=1.5)
            label(ax, min(lx[a], lx[b]) + 0.15, y + 0.1, text, size=7.8, ha="left", va="bottom", bg=True)
            y -= 0.78
    save_fig(fig, "fig3_4_sequence_diagram.png")


# Figure 3.5 - system flow chart
def draw_fig3_5():
    set_scale(1.1)
    fig, ax = canvas(8.6, 10.2)
    cx, w, h = 4.3, 4.8, 0.62
    steps = [
        ("Start: Continuous ICU Stream", 9.6, FILL_BLUE, NAVY, True),
        ("Receive Vitals & Lab Telemetry", 8.55, FILL_GREY, BORDER_COL, False),
        ("Append to 90-min Ring Buffer (18 steps)", 7.5, FILL_GREY, BORDER_COL, False),
        ("Impute Missing Data & Apply Normalization", 6.45, FILL_GREY, BORDER_COL, False),
        ("Execute Ensemble Inference (s48, c93, s45)", 5.4, FILL_GREEN, "#065F46", False),
        ("Compute Temporal Attention & SHAP Values", 4.35, FILL_AMBER, "#92400E", False),
    ]
    for text, y, fc, ec, rounded in steps:
        box(ax, cx - w / 2, y - h / 2, w, h, fc, ec, lw=1.8, rounded=rounded)
        label(ax, cx, y, text, size=9.5, bold=True, color=ec if rounded else TEXT_DARK)
    for (_, y1, *_), (_, y2, *_) in zip(steps, steps[1:]):
        arrow(ax, (cx, y1 - h / 2), (cx, y2 + h / 2))

    dy, dh, dw = 2.85, 0.72, 2.6
    ax.add_patch(Polygon([(cx, dy + dh), (cx + dw, dy), (cx, dy - dh), (cx - dw, dy)],
                         closed=True, facecolor=FILL_RED, edgecolor=RED_ALERT, linewidth=2))
    label(ax, cx, dy, "Persistence threshold met?\n(≥ 2 consecutive high-risk scores)",
          size=9, bold=True, color=RED_ALERT)
    arrow(ax, (cx, steps[-1][1] - h / 2), (cx, dy + dh))

    uy = 1.15
    box(ax, cx - w / 2, uy - h / 2, w, h, "#FEE2E2", RED_ALERT, lw=1.8, rounded=True)
    label(ax, cx, uy, "Update Dashboard & Dispatch Siren Alert", size=9.5, bold=True, color=RED_ALERT)
    arrow(ax, (cx, dy - dh), (cx, uy + h / 2), color=RED_ALERT, lw=1.8)
    label(ax, cx + 0.12, (dy - dh + uy + h / 2) / 2, "Yes (High Risk)", size=9, ha="left", color=RED_ALERT, bold=True)

    recv_y = steps[1][1]
    rx = 7.95
    polyline_arrow(ax, [(cx + dw, dy), (rx, dy), (rx, recv_y), (cx + w / 2, recv_y)], color=GREEN_OK)
    label(ax, (cx + dw + rx) / 2, dy + 0.1, "No", size=9, va="bottom", color=GREEN_OK, bold=True)
    label(ax, rx + 0.12, (dy + recv_y) / 2, "Transient / Normal: wait for next packet",
          size=8.5, rotation=90, color=GREEN_OK, ha="left")

    lx = 0.65
    polyline_arrow(ax, [(cx - w / 2, uy), (lx, uy), (lx, recv_y), (cx - w / 2, recv_y)], color=NAVY)
    label(ax, lx - 0.12, (uy + recv_y) / 2, "Next 5-min packet", size=8.5, rotation=90, ha="right")
    save_fig(fig, "fig3_5_system_flowchart.png")


# Figure 4.1 - structured functional decomposition chart
def draw_fig4_1():
    set_scale(1.36)
    fig, ax = canvas(11, 5.0)
    rw, rh, ry = 3.6, 1.0, 3.95
    box(ax, 5.5 - rw / 2, ry, rw, rh, NAVY, "black", lw=1.5, rounded=True)
    label(ax, 5.5, ry + rh / 2, "1.0 SynCura Predictive\nMonitoring System", size=10.5, bold=True, color="white")

    l1 = [
        ("1.1 Data Ingestion\n& Buffering", "1.1.1 Vitals Receiver\n1.1.2 90-min Ring Queue"),
        ("1.2 Preprocessing\n& Imputation", "1.2.1 Forward-Fill\n1.2.2 Normalization"),
        ("1.3 Ensemble Deep\nLearning Engine", "1.3.1 AttentionLSTM\n1.3.2 Logit Ensemble"),
        ("1.4 Explainability\n& Clinical UI", "1.4.1 SHAP Attributor\n1.4.2 React Live Ward"),
    ]
    bw, gap = 2.6, 0.13
    xs = [0.05 + bw / 2 + i * (bw + gap) for i in range(len(l1))]
    l1_top, l1_h = 2.95, 1.0
    l2_top, l2_h = 1.25, 1.2
    bus_y = (ry + l1_top) / 2
    ax.plot([5.5, 5.5], [ry, bus_y], color=NAVY, lw=1.6)
    ax.plot([xs[0], xs[-1]], [bus_y, bus_y], color=NAVY, lw=1.6)
    for (title, subs), x in zip(l1, xs):
        ax.plot([x, x], [bus_y, l1_top], color=NAVY, lw=1.6)
        box(ax, x - bw / 2, l1_top - l1_h, bw, l1_h, FILL_BLUE, NAVY, lw=1.6)
        label(ax, x, l1_top - l1_h / 2, title, size=9, bold=True, color=NAVY)
        ax.plot([x, x], [l1_top - l1_h, l2_top], color=BORDER_COL, lw=1.3)
        box(ax, x - bw / 2, l2_top - l2_h, bw, l2_h, FILL_GREY, BORDER_COL, lw=1.3)
        label(ax, x, l2_top - l2_h / 2, subs, size=8.5)
    save_fig(fig, "fig4_1_structured_chart.png")


if __name__ == "__main__":
    draw_fig1_1()
    draw_fig3_1()
    draw_fig3_2()
    draw_fig3_3()
    draw_fig3_4()
    draw_fig3_5()
    draw_fig4_1()
