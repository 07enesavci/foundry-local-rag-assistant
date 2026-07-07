"""Proje degerlendirme ve test paneli / Project evaluation and test dashboard"""
import os
import subprocess
import sys

import streamlit as st

st.set_page_config(
    page_title="Evaluation | RAG Platform",
    page_icon="📋",
    layout="wide",
)

st.markdown("""
<style>
.page-header {
    background: linear-gradient(135deg, #6b21a8 0%, #4a1272 100%);
    border-radius: 14px; padding: 28px 36px; color: white; margin-bottom: 28px;
}
.page-header h2 { margin: 0 0 6px 0; font-size: 1.8rem; font-weight: 700; }
.page-header p  { margin: 0; opacity: 0.85; font-size: 1rem; }

.check-ok {
    background: #e8f5e9; border: 1px solid #a5d6a7;
    border-radius: 8px; padding: 6px 14px;
    color: #1b5e20; font-size: 0.88rem; margin: 3px 0;
    display: flex; align-items: center; gap: 8px;
}
.check-fail {
    background: #fce4ec; border: 1px solid #f48fb1;
    border-radius: 8px; padding: 6px 14px;
    color: #880e4f; font-size: 0.88rem; margin: 3px 0;
    display: flex; align-items: center; gap: 8px;
}
.score-badge {
    display: inline-block;
    background: #6b21a8; color: white;
    border-radius: 20px; padding: 6px 20px;
    font-size: 1.1rem; font-weight: 700; margin: 12px 0;
}
.section-head {
    border-left: 4px solid #6b21a8;
    padding-left: 12px;
    margin: 16px 0 8px 0;
    font-weight: 700; font-size: 1rem; color: #4a1272;
}
.info-card {
    background: #f3e8ff;
    border: 1px solid #d8b4fe;
    border-radius: 10px; padding: 14px 18px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# ── Lang ──────────────────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

c1, c2 = st.columns([9, 1])
with c2:
    if st.button("🇬🇧 EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

if TR:
    st.markdown("""<div class="page-header">
        <h2>📋 Degerlendirme</h2>
        <p>Proje Durumu · Fonksiyonel Test · Performans Analizi</p>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="page-header">
        <h2>📋 Evaluation</h2>
        <p>Project Status · Functional Testing · Performance Analysis</p>
    </div>""", unsafe_allow_html=True)

PYTHON = sys.executable
BASE = os.path.dirname(os.path.dirname(__file__))


def run_script(rel_path: str, timeout: int, stdin: str = "") -> tuple[str, bool]:
    full = os.path.join(BASE, rel_path)
    if not os.path.exists(full):
        return f"Dosya bulunamadi / File not found: {rel_path}", False
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run(
            [PYTHON, full],
            capture_output=True, text=True,
            timeout=timeout, cwd=BASE,
            input=stdin or "",
            encoding="utf-8", env=env,
        )
        out = result.stdout or ""
        if result.stderr:
            out += f"\n--- STDERR ---\n{result.stderr}"
        return out, result.returncode == 0
    except subprocess.TimeoutExpired:
        return f"Timeout ({timeout}s)", False
    except Exception as e:
        return f"Hata / Error: {e}", False


def parse_checklist(output: str):
    """[OK] / [!!] satirlarini ayristir."""
    ok_lines, fail_lines = [], []
    for line in output.splitlines():
        stripped = line.strip()
        if stripped.startswith("[OK]"):
            ok_lines.append(stripped[4:].strip())
        elif stripped.startswith("[!!]"):
            fail_lines.append(stripped[4:].strip())
    return ok_lines, fail_lines


def parse_test_results(output: str):
    """[PASS] / [FAIL] satirlarini ayristir."""
    passes, fails = [], []
    current = ""
    for line in output.splitlines():
        stripped = line.strip()
        if stripped.startswith("[PASS]"):
            current = stripped[6:].strip()
            passes.append(current)
        elif stripped.startswith("[FAIL]"):
            current = stripped[6:].strip()
            fails.append(current)
    return passes, fails


# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "📁 " + ("Proje Durumu" if TR else "Project Status"),
    "🧪 " + ("Fonksiyonel Test" if TR else "Functional Test"),
    "⚡ " + ("Performans" if TR else "Performance"),
])

# ── Tab 1: Project Status ──────────────────────────────────────────────────────
with tab1:
    if TR:
        st.markdown("""<div class="info-card">
            Proje kontrol listesini calistir ve tum bilesenlerin tam oldugunu dogrula.
            Foundry Local gerekmez — hizli (~2s).
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class="info-card">
            Run the project checklist to verify all components are complete.
            No Foundry Local needed — fast (~2s).
        </div>""", unsafe_allow_html=True)

    if st.button(
        "▶ " + ("Kontrol Listesini Calistir" if TR else "Run Checklist"),
        key="run_checklist", type="primary", use_container_width=True,
    ):
        with st.spinner("Kontrol ediliyor / Checking..." if TR else "Checking..."):
            output, success = run_script(
                "exercises/week6/01_project_checklist.py", timeout=30
            )
        st.session_state["checklist_output"] = output
        st.session_state["checklist_ok"] = success

    if "checklist_output" in st.session_state:
        output = st.session_state["checklist_output"]
        ok_lines, fail_lines = parse_checklist(output)
        total = len(ok_lines) + len(fail_lines)
        pct = int(len(ok_lines) / total * 100) if total else 0

        st.markdown(
            f'<div class="score-badge">{"Puan / Score" if TR else "Score"}: '
            f'{len(ok_lines)}/{total} ({pct}%)</div>',
            unsafe_allow_html=True,
        )

        if pct == 100:
            st.success("✅ " + ("Proje eksiksiz! Sunum icin hazir." if TR else "Project complete! Ready for presentation."))
        elif pct >= 80:
            st.info("👍 " + (f"Neredeyse tamam. {len(fail_lines)} eksik." if TR else f"Almost done. {len(fail_lines)} missing."))
        else:
            st.warning("📚 " + (f"{len(fail_lines)} eksik dosya var." if TR else f"{len(fail_lines)} files missing."))

        if ok_lines:
            st.markdown(f'<div class="section-head">{"Tamamlandi" if TR else "Completed"} ({len(ok_lines)})</div>', unsafe_allow_html=True)
            for line in ok_lines:
                st.markdown(f'<div class="check-ok">✅ {line}</div>', unsafe_allow_html=True)

        if fail_lines:
            st.markdown(f'<div class="section-head">{"Eksik" if TR else "Missing"} ({len(fail_lines)})</div>', unsafe_allow_html=True)
            for line in fail_lines:
                st.markdown(f'<div class="check-fail">❌ {line}</div>', unsafe_allow_html=True)

        with st.expander("📄 " + ("Tam Cikti / Full Output" if TR else "Full Output")):
            st.code(output, language="text")

# ── Tab 2: Functional Test ─────────────────────────────────────────────────────
with tab2:
    if TR:
        st.markdown("""<div class="info-card">
            RAG pipeline'ini sistematik olarak test et: 5 cevaplanabilir + 3 cevaplanamaz + 2 kenar durum = 10 soru.
            <br><strong>On kosul:</strong> exercises/week4/02_rag_pipeline.py calistirilmis olmali.
            <br><strong>Sure:</strong> ~5-10 dakika (her iki model de yukleniyor).
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class="info-card">
            Systematically test the RAG pipeline: 5 answerable + 3 unanswerable + 2 edge cases = 10 tests.
            <br><strong>Prerequisite:</strong> exercises/week4/02_rag_pipeline.py must have been run.
            <br><strong>Duration:</strong> ~5-10 minutes (both models load).
        </div>""", unsafe_allow_html=True)

    st.warning("⚡ " + ("Foundry Local gerektirir — uzun surebilir." if TR else "Requires Foundry Local — may take a while."))

    if st.button(
        "▶ " + ("Fonksiyonel Testi Calistir" if TR else "Run Functional Test"),
        key="run_functional", type="primary",
    ):
        with st.spinner("Test calistiriliyor / Running test..." if TR else "Running test..."):
            output, success = run_script(
                "exercises/week5/01_functional_test.py", timeout=600
            )
        st.session_state["func_output"] = output
        st.session_state["func_ok"] = success

    if "func_output" in st.session_state:
        output = st.session_state["func_output"]
        passes, fails = parse_test_results(output)
        total = len(passes) + len(fails)

        if total > 0:
            pct = int(len(passes) / total * 100)
            st.markdown(
                f'<div class="score-badge">{"Sonuc / Result" if TR else "Result"}: '
                f'{len(passes)}/{total} PASS ({pct}%)</div>',
                unsafe_allow_html=True,
            )
            if pct == 100:
                st.success("✅ " + ("Tum testler gecti!" if TR else "All tests passed!"))
            elif pct >= 70:
                st.info("👍 " + (f"Sistem calisiyor. {len(fails)} basarisiz." if TR else f"System working. {len(fails)} failed."))
            else:
                st.warning("⚠️ " + ("Prompt veya retrieval ayarla." if TR else "Tune prompt or retrieval."))

            if passes:
                st.markdown(f'<div class="section-head">PASS ({len(passes)})</div>', unsafe_allow_html=True)
                for p in passes:
                    st.markdown(f'<div class="check-ok">✅ {p}</div>', unsafe_allow_html=True)
            if fails:
                st.markdown(f'<div class="section-head">FAIL ({len(fails)})</div>', unsafe_allow_html=True)
                for f in fails:
                    st.markdown(f'<div class="check-fail">❌ {f}</div>', unsafe_allow_html=True)

        with st.expander("📄 " + ("Tam Cikti / Full Output" if TR else "Full Output")):
            st.code(output, language="text")

# ── Tab 3: Performance ─────────────────────────────────────────────────────────
with tab3:
    if TR:
        st.markdown("""<div class="info-card">
            5 sorgunun yanit suresini olc: embedding, arama ve uretim adimlarini karsilastir.
            <br><strong>On kosul:</strong> exercises/week4/02_rag_pipeline.py calistirilmis olmali.
            <br><strong>Sure:</strong> ~8-15 dakika.
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class="info-card">
            Measure response time for 5 queries: compare embedding, search, and generation steps.
            <br><strong>Prerequisite:</strong> exercises/week4/02_rag_pipeline.py must have been run.
            <br><strong>Duration:</strong> ~8-15 minutes.
        </div>""", unsafe_allow_html=True)

    st.warning("⚡ " + ("Foundry Local gerektirir." if TR else "Requires Foundry Local."))

    if st.button(
        "▶ " + ("Performans Testini Calistir" if TR else "Run Performance Test"),
        key="run_perf", type="primary",
    ):
        with st.spinner("Performans olculuyor / Measuring performance..." if TR else "Measuring performance..."):
            output, success = run_script(
                "exercises/week5/02_performance_test.py", timeout=900
            )
        st.session_state["perf_output"] = output
        st.session_state["perf_ok"] = success

    if "perf_output" in st.session_state:
        output = st.session_state["perf_output"]

        # Parse timing lines (lines containing ":")
        embed_times, gen_times, totals = [], [], []
        for line in output.splitlines():
            s = line.strip()
            if s.startswith("Embedding") and ":" in s:
                try:
                    embed_times.append(float(s.split(":")[1].strip().rstrip("s")))
                except ValueError:
                    pass
            elif s.startswith("Generate") and ":" in s:
                try:
                    gen_times.append(float(s.split(":")[1].strip().rstrip("s")))
                except ValueError:
                    pass
            elif s.startswith("TOPLAM") and ":" in s:
                try:
                    totals.append(float(s.split(":")[1].strip().rstrip("s")))
                except ValueError:
                    pass

        if totals:
            avg = sum(totals) / len(totals)
            st.metric(
                "Ortalama Sure / Avg Time" if TR else "Avg Response Time",
                f"{avg:.1f}s",
                delta=f"min: {min(totals):.1f}s  max: {max(totals):.1f}s",
            )

            if embed_times and gen_times:
                col_e, col_g = st.columns(2)
                with col_e:
                    st.metric(
                        "Embedding Ort." if TR else "Avg Embedding",
                        f"{sum(embed_times)/len(embed_times):.2f}s",
                    )
                with col_g:
                    st.metric(
                        "Generation Ort." if TR else "Avg Generation",
                        f"{sum(gen_times)/len(gen_times):.2f}s",
                    )

            if st.session_state.get("perf_ok"):
                st.success("✅ " + ("Performans testi tamamlandi." if TR else "Performance test complete."))

        with st.expander("📄 " + ("Tam Cikti / Full Output" if TR else "Full Output")):
            st.code(output, language="text")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
if TR:
    st.caption("📁 Testleri terminalde de calistirabilisin: `python exercises/week5/01_functional_test.py`")
else:
    st.caption("📁 You can also run tests in terminal: `python exercises/week5/01_functional_test.py`")
