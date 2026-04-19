import streamlit as st
from agent.agent import run_agent
from agent.planner import create_plan
from utils.constants import DEFAULT_USER_ID
from tools.attendance import get_attendance
from tools.marks import get_marks
import pandas as pd
import datetime

# ──────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────
st.set_page_config(
    page_title="EduPilot — Smart ERP",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────────
# DESIGN SYSTEM CSS
# ──────────────────────────────────────────────────
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">

<style>
/* ─── TOKENS ─────────────────────────────────────── */
:root {
  --bg:     #0a0e1a;
  --bg2:    #0f1424;
  --bg3:    #141928;
  --b:      rgba(255,255,255,0.07);
  --b2:     rgba(255,255,255,0.13);
  --t1:     #f1f5f9;
  --t2:     #94a3b8;
  --t3:     #3d4f6e;
  --ind:    #6366f1;
  --cyn:    #06b6d4;
  --grn:    #10b981;
  --ylw:    #f59e0b;
  --red:    #ef4444;
}
html, body, [class*="css"], .stApp {
  font-family: 'Inter', poppins !important;
  background: var(--bg) !important;
  color: var(--t1) !important;
  font-size: 18px;
}
#MainMenu, footer, header, .stDeployButton { display: none !important; }
.main .block-container { padding: 3rem 4rem 6rem !important;
  max-width: 100% !important;}

/* ─── SIDEBAR ────────────────────────────────────── */
section[data-testid="stSidebar"] {
  background: var(--bg2) !important;
  border-right: 1px solid var(--b) !important;
  width: 260px !important;
}
section[data-testid="stSidebar"] > div { padding-top: 0 !important; }

.sb-logo {
  padding: 24px 20px 18px;
  border-bottom: 1px solid var(--b);
  margin-bottom: 6px;
}
.sb-pill {
  display: inline-flex; align-items: center;
  background: linear-gradient(135deg, var(--ind), var(--cyn));
  border-radius: 8px; padding: 5px 10px; margin-bottom: 10px;
  font-size: 0.82rem; font-weight: 700; color: #fff;
}
.sb-name { font-family: 'Space Grotesk', sans-serif; font-size: 1.2rem; font-weight: 700; color: var(--t1); letter-spacing: -0.5px; }
.sb-sub  { font-size: 0.63rem; letter-spacing: 2px; text-transform: uppercase; color: var(--t3); font-weight: 600; margin-top: 2px; }
.nav-lbl { font-size: 0.62rem; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: var(--t3); padding: 14px 20px 6px; }

div[data-testid="stRadio"] > label { display: none !important; }
div[data-testid="stRadio"] > div   { display: flex; flex-direction: column; gap: 2px; padding: 0 10px; }
div[data-testid="stRadio"] > div > label {
  padding: 9px 12px !important;
  border-radius: 9px !important;
  font-size: 0.85rem !important;
  font-weight: 500 !important;
  color: var(--t3) !important;
  border: 1px solid transparent !important;
  transition: all 0.15s !important;
}
div[data-testid="stRadio"] > div > label:hover {
  background: rgba(99,102,241,0.07) !important;
  color: var(--t2) !important;
}
div[data-testid="stRadio"] > div > label[data-checked="true"] {
  background: rgba(99,102,241,0.1) !important;
  color: #818cf8 !important;
  border-color: rgba(99,102,241,0.22) !important;
}

.sb-user {
  margin: 20px 12px 16px;
  background: var(--bg3);
  border: 1px solid var(--b);
  border-radius: 11px;
  padding: 12px 14px;
  display: flex; align-items: center; gap: 10px;
}
.sb-av {
  width: 34px; height: 34px; border-radius: 50%;
  background: linear-gradient(135deg, var(--ind), var(--cyn));
  display: flex; align-items: center; justify-content: center;
  font-size: 0.78rem; font-weight: 700; color: #fff; flex-shrink: 0;
}
.sb-uname { font-size: 0.82rem; font-weight: 600; color: var(--t1); }
.sb-urole { font-size: 0.68rem; color: var(--t3); margin-top: 1px; }

/* ─── PAGE HEADER ────────────────────────────────── */
.ph {
  margin-bottom: 26px;
  padding-bottom: 20px;
  border-bottom: 1px solid var(--b);
  display: flex; align-items: flex-end; justify-content: space-between;
}
.ph-title {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 1.7rem; font-weight: 700;
  color: var(--t1); letter-spacing: -0.75px; line-height: 1.2;
  font-size: 2.4rem !important;
}
.ph-title .ac { color: var(--ind); }
.ph-sub { font-size: 0.82rem; color: var(--t3); margin-top: 4px; }
.ph-chip {
  font-size: 0.72rem; font-weight: 600; color: var(--t3);
  background: var(--bg3); border: 1px solid var(--b);
  border-radius: 8px; padding: 5px 10px;
}

/* ─── ALERT ──────────────────────────────────────── */
.alert-w {
  display: flex; align-items: center; gap: 10px;
  background: rgba(245,158,11,0.06);
  border: 1px solid rgba(245,158,11,0.2);
  border-left: 3px solid var(--ylw);
  border-radius: 10px; padding: 11px 16px;
  margin-bottom: 12px; font-size: 0.83rem; color: #fcd34d;
}

/* ─── KPI CARDS ──────────────────────────────────── */
.kpi-row { display: grid; gap: 22px; margin-bottom: 26px; }
.kpi-4   { grid-template-columns: repeat(4, 1fr); }
.kpi-3   { grid-template-columns: repeat(3, 1fr); }

.kpi {
  background: var(--bg2);
  border: 1px solid var(--b);
  border-radius: 14px;
  padding: 20px 22px 18px;
  position: relative; overflow: hidden;
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
.kpi:hover { transform: translateY(-2px); border-color: var(--b2); box-shadow: 0 12px 36px rgba(0,0,0,0.3); }
.kpi::before {
  content: ''; position: absolute;
  top: 0; left: 18px; right: 18px; height: 2px;
  border-radius: 0 0 4px 4px;
}
.kpi.ki::before { background: linear-gradient(90deg, #6366f1, #a5b4fc); }
.kpi.kc::before { background: linear-gradient(90deg, #06b6d4, #67e8f9); }
.kpi.kg::before { background: linear-gradient(90deg, #10b981, #6ee7b7); }
.kpi.kr::before { background: linear-gradient(90deg, #ef4444, #fca5a5); }

.kpi-glow {
  position: absolute; top: -10px; right: -10px;
  width: 80px; height: 80px; border-radius: 50%; filter: blur(40px); opacity: 0.08;
}
.gi { background: #6366f1; } .gc { background: #06b6d4; }
.gg { background: #10b981; } .gr { background: #ef4444; }

.kpi-icon {
  width: 36px; height: 36px; border-radius: 9px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1rem; margin-bottom: 14px;
}
.ii { background: rgba(99,102,241,0.12); }
.ic { background: rgba(6,182,212,0.12);  }
.ig { background: rgba(16,185,129,0.12); }
.ir { background: rgba(239,68,68,0.12);  }

.kpi-lbl { font-size: 0.67rem; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--t3); margin-bottom: 6px; }
.kpi-val {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 2.8rem !important; font-weight: 700; color: var(--t1);
  letter-spacing: -1px; line-height: 1;
}
.kpi-val .u { font-size: 1rem; color: var(--t3); font-weight: 500; letter-spacing: 0; }
.kpi-val.sm { font-size: 1.4rem; letter-spacing: -0.3px; }

.bdg {
  display: inline-flex; align-items: center; margin-top: 10px;
  padding: 3px 9px; border-radius: 20px;
  font-size: 0.67rem; font-weight: 600;
}
.bg  { background: rgba(16,185,129,0.1);  color: #34d399; border: 1px solid rgba(16,185,129,0.2); }
.bb  { background: rgba(99,102,241,0.1);  color: #818cf8; border: 1px solid rgba(99,102,241,0.2); }
.by  { background: rgba(245,158,11,0.1);  color: #fbbf24; border: 1px solid rgba(245,158,11,0.2); }
.brd { background: rgba(239,68,68,0.1);   color: #f87171; border: 1px solid rgba(239,68,68,0.2); }

/* ─── CONTENT CARDS ──────────────────────────────── */
.card {
  background: var(--bg2); border: 1px solid var(--b);
  border-radius: 14px; height: 100%;
   padding: 28px 30px !important;
}
.c-title {
  font-size: 0.68rem; font-weight: 700; letter-spacing: 2px;
  text-transform: uppercase; color: var(--t3); margin-bottom: 18px;
  display: flex; align-items: center; gap: 8px;
}
.c-title::after { content: ''; flex: 1; height: 1px; background: var(--b); }

/* ─── SUBJECT ROWS ───────────────────────────────── */
.sr { display: flex; align-items: center; justify-content: space-between; padding: 12px 0; border-bottom: 1px solid var(--b); }
.sr:last-child { border-bottom: none; }
.sl  { display: flex; align-items: center; gap: 10px; }
.dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.dg  { background: #34d399; box-shadow: 0 0 5px rgba(52,211,153,0.4); }
.db  { background: #818cf8; box-shadow: 0 0 5px rgba(129,140,248,0.4); }
.dy  { background: #fbbf24; box-shadow: 0 0 5px rgba(251,191,36,0.4); }
.dr  { background: #f87171; box-shadow: 0 0 5px rgba(248,113,113,0.4); }
.sn  { font-size: 0.86rem; font-weight: 500; color: var(--t1); }
.srr { display: flex; align-items: center; gap: 12px; }
.bar { width: 72px; height: 4px; background: rgba(255,255,255,0.06); border-radius: 4px; overflow: hidden; }
.fill { height: 100%; border-radius: 4px; }
.fg { background: linear-gradient(90deg, #10b981, #34d399); }
.fb { background: linear-gradient(90deg, #6366f1, #818cf8); }
.fy { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
.fr { background: linear-gradient(90deg, #ef4444, #f87171); }
.sc-s { font-size: 0.86rem; font-weight: 700; min-width: 42px; text-align: right; }
.cg { color: #34d399; } .cb { color: #818cf8; } .cy { color: #fbbf24; } .cr { color: #f87171; }

/* ─── DETAIL ROWS ────────────────────────────────── */
.dr-row { display: flex; align-items: center; justify-content: space-between; padding: 13px 0; border-bottom: 1px solid var(--b); font-size: 0.86rem; }
.dr-row:last-child { border-bottom: none; }
.dk { color: var(--t3); font-weight: 500; }
.dv { color: var(--t1); font-weight: 600; }

/* ─── PROGRESS ───────────────────────────────────── */
.prog-trk { background: rgba(255,255,255,0.05); border-radius: 100px; height: 10px; overflow: hidden; }
.prog-fil { height: 100%; border-radius: 100px; }
.p-ok   { background: linear-gradient(90deg, var(--ind), var(--cyn)); }
.p-warn { background: linear-gradient(90deg, var(--ylw), var(--red)); }

/* ─── CHAT ───────────────────────────────────────── */
.chat-shell {
  background: var(--bg2); border: 1px solid var(--b); border-radius: 16px; overflow: hidden;
}
.chat-topbar {
  background: var(--bg3); border-bottom: 1px solid var(--b);
  padding: 13px 20px; display: flex; align-items: center; justify-content: space-between;
}
.ct-left { display: flex; align-items: center; gap: 10px; }
.ct-dot  { width: 8px; height: 8px; border-radius: 50%; background: #22c55e; box-shadow: 0 0 0 3px rgba(34,197,94,0.15); }
.ct-name { font-weight: 700; font-size: 0.88rem; color: var(--t1); }
.ct-sub  { font-size: 0.68rem; color: var(--t3); margin-top: 1px; }
.ct-bdg  {
  font-size: 0.65rem; font-weight: 600; letter-spacing: 1px; text-transform: uppercase;
  background: rgba(99,102,241,0.1); color: #818cf8;
  border: 1px solid rgba(99,102,241,0.2); border-radius: 6px; padding: 3px 8px;
}

.chat-msgs {
  padding: 20px 18px; min-height: 500px;
  max-height: 600px;
  overflow-y: auto; display: flex; flex-direction: column; gap: 16px;
}
.chat-msgs::-webkit-scrollbar { width: 3px; }
.chat-msgs::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.3); border-radius: 3px; }

.ch-empty {
  flex: 1; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  text-align: center; padding: 48px 20px; gap: 6px;
}
.ce-icon  { font-size: 2.4rem; margin-bottom: 4px; }
.ce-title { font-size: 0.92rem; font-weight: 600; color: #334155; }
.hint-wrap { margin-top: 10px; display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; }
.hint {
  background: var(--bg3); border: 1px solid var(--b);
  border-radius: 8px; padding: 4px 10px;
  font-size: 0.76rem; color: var(--t2);
}

.brow-u { display: flex; justify-content: flex-end; }
.bu {
  background: linear-gradient(135deg, #4f46e5, #6366f1);
  color: #fff; padding: 10px 15px;
  border-radius: 16px 16px 4px 16px; max-width: 65%;
  font-size: 0.85rem; line-height: 1.65;
  box-shadow: 0 4px 16px rgba(99,102,241,0.25);
}
.brow-a { display: flex; align-items: flex-start; gap: 10px; }
.aav {
  width: 28px; height: 28px; border-radius: 50%;
  background: linear-gradient(135deg, var(--ind), var(--cyn));
  display: flex; align-items: center; justify-content: center;
  font-size: 0.7rem; font-weight: 700; color: #fff; flex-shrink: 0; margin-top: 1px;
}
.ba {
  background: var(--bg3); border: 1px solid var(--b);
  color: #cbd5e1; padding: 10px 15px;
  border-radius: 4px 16px 16px 16px; max-width: 78%;
  font-size: 0.85rem; line-height: 1.7;
}
.pchip {
  display: inline-block; margin-bottom: 7px;
  background: rgba(6,182,212,0.08); border: 1px solid rgba(6,182,212,0.2);
  color: #67e8f9; font-size: 0.67rem; font-weight: 600;
  padding: 2px 8px; border-radius: 6px;
  letter-spacing: 0.5px; text-transform: uppercase;
}

/* Chat input */
[data-testid="stChatInputContainer"] {
  background: var(--bg3) !important;
  border: 1px solid var(--b) !important;
  border-radius: 12px !important;
  margin: 10px 18px 18px !important;
  padding: 4px 6px !important;
}
[data-testid="stChatInputContainer"]:focus-within {
  border-color: rgba(99,102,241,0.45) !important;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.08) !important;
}
[data-testid="stChatInput"] textarea {
  background: transparent !important;
  color: var(--t1) !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.87rem !important;
}

/* Chip buttons */
.stButton > button {
  background: var(--bg3) !important;
  border: 1px solid var(--b) !important;
  border-radius: 8px !important;
  color: var(--t2) !important;
  font-size: 0.78rem !important;
  font-weight: 500 !important;
  padding: 7px 12px !important;
  transition: all 0.15s !important;
  width: 100% !important;
}
.stButton > button:hover {
  border-color: rgba(99,102,241,0.4) !important;
  color: #818cf8 !important;
  background: rgba(99,102,241,0.07) !important;
}

/* Hide Streamlit metric defaults */
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"],
[data-testid="stMetricDelta"] { display: none !important; }

/* Column spacing */
[data-testid="stHorizontalBlock"] { gap: 14px !important; }
[data-testid="column"] { padding: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
        <div class="sb-pill">✦ EduPilot</div>
        <div class="sb-name">EduPilot</div>
        <div class="sb-sub">Smart ERP Platform</div>
    </div>
    <div class="nav-lbl">Navigation</div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "nav",
        ["📊  Dashboard", "📅  Attendance", "📘  Marks", "🤖  AI Assistant"],
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sb-user">
        <div class="sb-av">ST</div>
        <div>
            <div class="sb-uname">Student</div>
            <div class="sb-urole">B.Tech · Sem 4</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ──────────────────────────────────────────────────
# SESSION + SHARED STATE
# ──────────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

today_str = datetime.date.today().strftime("%b %d, %Y")

# ──────────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────────
def score_meta(v):
    if v >= 70: return "dg", "fg", "cg", "bg",  "Good"
    if v >= 55: return "db", "fb", "cb", "bb",  "Average"
    if v >= 40: return "dy", "fy", "cy", "by",  "Needs Work"
    return          "dr", "fr", "cr", "brd", "Critical"

def att_meta(p):
    if p >= 85: return "bg",  "Excellent"
    if p >= 75: return "bb",  "On Track"
    if p >= 60: return "by",  "At Risk"
    return          "brd", "Critical"

def marks_meta(a):
    if a >= 75: return "bg",  "Distinction"
    if a >= 60: return "bb",  "Good"
    if a >= 50: return "by",  "Average"
    return          "brd", "Below Pass"


# ══════════════════════════════════════════════════
# DASHBOARD
# ══════════════════════════════════════════════════
if "Dashboard" in menu:
    att_data   = get_attendance(DEFAULT_USER_ID)
    marks_data = get_marks(DEFAULT_USER_ID)
    pct        = att_data["percentage"]
    avg        = round(sum(marks_data.values()) / len(marks_data), 1)
    best       = max(marks_data, key=marks_data.get)
    ab, al     = att_meta(pct)
    mb, ml     = marks_meta(avg)

    st.markdown(f"""
    <div class="ph">
      <div>
        <div class="ph-title">Academic <span class="ac">Overview</span></div>
        <div class="ph-sub">All your performance metrics at a glance</div>
      </div>
      <div class="ph-chip">📅 {today_str}</div>
    </div>
    """, unsafe_allow_html=True)

    if pct < 75:
        st.markdown(f'<div class="alert-w">⚠️ &nbsp; Attendance is <strong>{pct}%</strong> — below the 75% minimum. Please attend more classes.</div>', unsafe_allow_html=True)
    if avg < 50:
        st.markdown(f'<div class="alert-w">⚠️ &nbsp; Average marks are <strong>{avg}</strong> — below pass mark. Review weaker subjects.</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="kpi-row kpi-4">
      <div class="kpi ki">
        <div class="kpi-glow gi"></div>
        <div class="kpi-icon ii">📊</div>
        <div class="kpi-lbl">Attendance</div>
        <div class="kpi-val">{pct}<span class="u">%</span></div>
        <span class="bdg {ab}">{al}</span>
      </div>
      <div class="kpi kc">
        <div class="kpi-glow gc"></div>
        <div class="kpi-icon ic">📈</div>
        <div class="kpi-lbl">Average Score</div>
        <div class="kpi-val">{avg}<span class="u">/100</span></div>
        <span class="bdg {mb}">{ml}</span>
      </div>
      <div class="kpi kg">
        <div class="kpi-glow gg"></div>
        <div class="kpi-icon ig">📚</div>
        <div class="kpi-lbl">Subjects</div>
        <div class="kpi-val">{len(marks_data)}</div>
        <span class="bdg bg">Enrolled</span>
      </div>
      <div class="kpi kr">
        <div class="kpi-glow gr"></div>
        <div class="kpi-icon ir">🏆</div>
        <div class="kpi-lbl">Top Subject</div>
        <div class="kpi-val sm">{best}</div>
        <span class="bdg bg">{marks_data[best]}/100</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_r = st.columns([3, 2], gap="medium")

    with col_l:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="c-title">Marks by Subject</div>', unsafe_allow_html=True)
        df = pd.DataFrame({"Subject": list(marks_data.keys()), "Marks": list(marks_data.values())})
        st.bar_chart(df.set_index("Subject"), height=420, color="#6366f1")
        st.markdown('</div>', unsafe_allow_html=True)

    with col_r:
        rows = ""
        for subj, score in sorted(marks_data.items(), key=lambda x: x[1], reverse=True):
            dc, fc, sc, _, _ = score_meta(score)
            rows += f"""<div class="sr">
              <div class="sl"><span class="dot {dc}"></span><span class="sn">{subj}</span></div>
              <div class="srr">
                <div class="bar"><div class="fill {fc}" style="width:{score}%"></div></div>
                <span class="sc-s {sc}">{score}/100</span>
              </div>
            </div>"""
        st.markdown(f'<div class="card"><div class="c-title">Subject Scores</div>{rows}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════
# ATTENDANCE
# ══════════════════════════════════════════════════
elif "Attendance" in menu:
    data   = get_attendance(DEFAULT_USER_ID)
    pct    = data["percentage"]
    missed = data["total"] - data["attended"]
    ab, al = att_meta(pct)
    warn   = pct < 75

    st.markdown(f"""
    <div class="ph">
      <div>
        <div class="ph-title">Attendance <span class="ac">Report</span></div>
        <div class="ph-sub">Track your class presence and academic standing</div>
      </div>
      <div class="ph-chip">📅 {today_str}</div>
    </div>
    """, unsafe_allow_html=True)

    if warn:
        st.markdown(f'<div class="alert-w">⚠️ &nbsp; Attendance is <strong>{pct}%</strong> — below the required 75%. Risk of academic action.</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="kpi-row kpi-3">
      <div class="kpi ki">
        <div class="kpi-glow gi"></div>
        <div class="kpi-icon ii">📊</div>
        <div class="kpi-lbl">Attendance %</div>
        <div class="kpi-val">{pct}<span class="u">%</span></div>
        <span class="bdg {ab}">{al}</span>
      </div>
      <div class="kpi kg">
        <div class="kpi-glow gg"></div>
        <div class="kpi-icon ig">✅</div>
        <div class="kpi-lbl">Classes Attended</div>
        <div class="kpi-val">{data['attended']}</div>
        <span class="bdg bg">Present</span>
      </div>
      <div class="kpi kr">
        <div class="kpi-glow gr"></div>
        <div class="kpi-icon ir">❌</div>
        <div class="kpi-lbl">Classes Missed</div>
        <div class="kpi-val">{missed}</div>
        <span class="bdg {'brd' if missed > 5 else 'by'}">Absent</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    cl, cr = st.columns(2, gap="medium")

    with cl:
        st.markdown(f"""
        <div class="card">
          <div class="c-title">Details</div>
          <div class="dr-row"><span class="dk">Classes Attended</span><span class="dv">{data['attended']}</span></div>
          <div class="dr-row"><span class="dk">Classes Missed</span><span class="dv">{missed}</span></div>
          <div class="dr-row"><span class="dk">Total Conducted</span><span class="dv">{data['total']}</span></div>
          <div class="dr-row"><span class="dk">Attendance %</span><span class="dv">{pct}%</span></div>
          <div class="dr-row"><span class="dk">Minimum Required</span><span class="dv">75%</span></div>
          <div class="dr-row"><span class="dk">Status</span><span class="dv"><span class="bdg {ab}">{al}</span></span></div>
        </div>
        """, unsafe_allow_html=True)

    with cr:
        fc     = "p-warn" if warn else "p-ok"
        vc     = "#f87171" if warn else "#34d399"
        needed = max(0, int((0.75 * data['total'] - data['attended']) / 0.25 + 1)) if warn else 0
        need_str = f"{needed} more classes" if warn else "✅ Requirement met"
        st.markdown(f"""
        <div class="card">
          <div class="c-title">Progress Tracker</div>
          <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:14px">
            <div>
              <div style="font-size:0.82rem;font-weight:600;color:var(--t2)">Your Attendance</div>
              <div style="font-family:'Space Grotesk',sans-serif;font-size:2rem;font-weight:700;color:{vc};letter-spacing:-1px;line-height:1;margin-top:4px">{pct}%</div>
            </div>
            <span class="bdg {ab}">{al}</span>
          </div>
          <div class="prog-trk"><div class="prog-fil {fc}" style="width:{pct}%"></div></div>
          <div style="display:flex;justify-content:space-between;margin-top:7px;font-size:0.7rem;color:var(--t3)">
            <span>0%</span><span style="color:var(--ylw);font-weight:600">75% minimum</span><span>100%</span>
          </div>
          <div style="height:20px"></div>
          <div class="dr-row"><span class="dk">Classes needed to reach 75%</span><span class="dv">{need_str}</span></div>
          <div class="dr-row"><span class="dk">Total classes conducted</span><span class="dv">{data['total']}</span></div>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════
# MARKS
# ══════════════════════════════════════════════════
elif "Marks" in menu:
    marks = get_marks(DEFAULT_USER_ID)
    avg   = round(sum(marks.values()) / len(marks), 1)
    best  = max(marks, key=marks.get)
    worst = min(marks, key=marks.get)
    mb, ml = marks_meta(avg)
    _, _, _, b_bdg, _ = score_meta(marks[best])
    _, _, _, w_bdg, _ = score_meta(marks[worst])

    st.markdown(f"""
    <div class="ph">
      <div>
        <div class="ph-title">Marks <span class="ac">Breakdown</span></div>
        <div class="ph-sub">Subject-wise scores and performance analysis</div>
      </div>
      <div class="ph-chip">📅 {today_str}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="kpi-row kpi-3">
      <div class="kpi kc">
        <div class="kpi-glow gc"></div>
        <div class="kpi-icon ic">📈</div>
        <div class="kpi-lbl">Average Score</div>
        <div class="kpi-val">{avg}<span class="u">/100</span></div>
        <span class="bdg {mb}">{ml}</span>
      </div>
      <div class="kpi kg">
        <div class="kpi-glow gg"></div>
        <div class="kpi-icon ig">🏆</div>
        <div class="kpi-lbl">Best Subject</div>
        <div class="kpi-val sm">{best}</div>
        <span class="bdg {b_bdg}">{marks[best]}/100</span>
      </div>
      <div class="kpi kr">
        <div class="kpi-glow gr"></div>
        <div class="kpi-icon ir">📌</div>
        <div class="kpi-lbl">Needs Focus</div>
        <div class="kpi-val sm">{worst}</div>
        <span class="bdg {w_bdg}">{marks[worst]}/100</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    cl, cr = st.columns([2, 3], gap="medium")

    with cl:
        rows = ""
        for subj, score in sorted(marks.items(), key=lambda x: x[1], reverse=True):
            dc, fc, sc, _, _ = score_meta(score)
            rows += f"""<div class="sr">
              <div class="sl"><span class="dot {dc}"></span><span class="sn">{subj}</span></div>
              <div class="srr">
                <div class="bar"><div class="fill {fc}" style="width:{score}%"></div></div>
                <span class="sc-s {sc}">{score}</span>
              </div>
            </div>"""
        st.markdown(f'<div class="card"><div class="c-title">All Subjects</div>{rows}</div>', unsafe_allow_html=True)

    with cr:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="c-title">Score Chart</div>', unsafe_allow_html=True)
        df = pd.DataFrame({"Subject": list(marks.keys()), "Marks": list(marks.values())})
        st.bar_chart(df.set_index("Subject"), height=310, color="#06b6d4")
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════
# AI ASSISTANT
# ══════════════════════════════════════════════════
elif "AI" in menu:
    st.markdown(f"""
    <div class="ph">
      <div>
        <div class="ph-title">AI <span class="ac">Assistant</span></div>
        <div class="ph-sub">Ask anything about your academic performance in natural language</div>
      </div>
      <div class="ph-chip">📅 {today_str}</div>
    </div>
    """, unsafe_allow_html=True)

    # Chat shell (top bar + messages)
    st.markdown("""
    <div class="chat-shell">
      <div class="chat-topbar">
        <div class="ct-left">
          <div class="ct-dot"></div>
          <div><div class="ct-name">EduPilot AI</div><div class="ct-sub">Powered by your ERP agent</div></div>
        </div>
        <div class="ct-bdg">● Online</div>
      </div>
      <div class="chat-msgs">
    """, unsafe_allow_html=True)

    if not st.session_state.chat_history:
        st.markdown("""
        <div class="ch-empty">
          <div class="ce-icon">🤖</div>
          <div class="ce-title">Your AI assistant is ready</div>
          <div class="hint-wrap">
            <span class="hint">What is my attendance?</span>
            <span class="hint">Which subject needs work?</span>
            <span class="hint">Am I at risk?</span>
            <span class="hint">Give me a study plan</span>
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for chat in st.session_state.chat_history:
            if chat["role"] == "user":
                st.markdown(f'<div class="brow-u"><div class="bu">{chat["message"]}</div></div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="brow-a"><div class="aav">AI</div><div class="ba">{chat["message"]}</div></div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)  # close .chat-msgs

    # Input sits inside the shell visually
    user_input = st.chat_input("Ask EduPilot AI anything…")

    st.markdown('</div>', unsafe_allow_html=True)  # close .chat-shell

    # Quick-start chips (only when empty)
    if not st.session_state.chat_history:
        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
        chip_labels = ["My attendance %", "Weakest subject", "Study tips", "Am I at risk?"]
        c1, c2, c3, c4 = st.columns(4)
        for col, chip in zip([c1, c2, c3, c4], chip_labels):
            with col:
                if st.button(chip, key=f"chip_{chip}", use_container_width=True):
                    st.session_state._chip = chip
                    st.rerun()

    # Handle chip selection
    if hasattr(st.session_state, "_chip"):
        user_input = st.session_state._chip
        del st.session_state._chip

    # Process message
    if user_input:
        st.session_state.chat_history.append({"role": "user", "message": user_input})
        plan     = create_plan(user_input)
        response = run_agent(user_input, DEFAULT_USER_ID)
        steps    = ", ".join(plan["steps"]) if isinstance(plan, dict) and "steps" in plan else str(plan)
        ai_msg   = f'<span class="pchip">🧠 {steps}</span><br>{response}'
        st.session_state.chat_history.append({"role": "ai", "message": ai_msg})
        st.rerun()