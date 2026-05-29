from __future__ import annotations

import importlib.util
import subprocess
import sys
from datetime import datetime
from pathlib import Path


INPUT_PATH = Path(r"D:\AgenticWorkspace\평가점수_샘플30명.xlsx")
OUTPUT_DIR = Path(r"D:\AgenticWorkspace\local-only\evaluation-report")
CHART_DIR = OUTPUT_DIR / "charts"
REPORT_PATH = OUTPUT_DIR / "평가점수_샘플30명_최종분석보고서_10페이지.docx"

REQUIRED_PACKAGES = {
    "pandas": "pandas",
    "openpyxl": "openpyxl",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "docx": "python-docx",
    "scipy": "scipy",
}


def install_missing_packages() -> None:
    missing = [
        package_name
        for import_name, package_name in REQUIRED_PACKAGES.items()
        if importlib.util.find_spec(import_name) is None
    ]
    if not missing:
        return

    print("필요한 라이브러리를 현재 Python에 설치합니다:", ", ".join(missing))
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "--upgrade", *missing]
    )


install_missing_packages()

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor
from matplotlib import font_manager
from scipy.stats import pearsonr

NAVY = "153B50"
TEAL = "197C83"
LIGHT_TEAL = "E7F4F4"
PALE_BLUE = "E8F0F5"
GOLD = "D89C34"
CORAL = "D56853"
DARK = "24323A"
GRAY = "5E6A71"
WHITE = "FFFFFF"

SCORE_COLUMNS = [
    "교육점수(10%)",
    "역량점수(30%)",
    "업적점수(50%)",
    "기여점수(10%)",
]
TOTAL_COLUMN = "가중합계"
BAND_ORDER = ["90점 이상", "80-89.99점", "70-79.99점", "70점 미만"]
BAND_COLORS = [TEAL, "55A5A2", GOLD, CORAL]


def configure_plot_style() -> None:
    font_path = Path(r"C:\Windows\Fonts\malgun.ttf")
    if font_path.exists():
        font_manager.fontManager.addfont(str(font_path))
        plt.rcParams["font.family"] = font_manager.FontProperties(
            fname=str(font_path)
        ).get_name()
    plt.rcParams["axes.unicode_minus"] = False
    sns.set_theme(style="whitegrid", font=plt.rcParams["font.family"])


def load_and_prepare_data() -> tuple[pd.DataFrame, float]:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            "입력 엑셀 파일을 찾을 수 없습니다.\n"
            f"확인할 경로: {INPUT_PATH}\n"
            "파일명이 '평가점수_샘플30명.xlsx'인지 확인해 주세요."
        )
    df = pd.read_excel(INPUT_PATH, sheet_name=0)
    required = ["사번", "이름", "부서", "직급", *SCORE_COLUMNS, TOTAL_COLUMN]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"필수 열 누락: {missing}")
    if df[required].isna().any().any():
        raise ValueError("분석에 필요한 열에 결측치가 있습니다.")

    calculated = (
        df["교육점수(10%)"] * 0.1
        + df["역량점수(30%)"] * 0.3
        + df["업적점수(50%)"] * 0.5
        + df["기여점수(10%)"] * 0.1
    )
    max_difference = float((calculated.round(2) - df[TOTAL_COLUMN]).abs().max())
    df["분석구간"] = pd.cut(
        df[TOTAL_COLUMN],
        bins=[-np.inf, 70, 80, 90, np.inf],
        labels=["70점 미만", "70-79.99점", "80-89.99점", "90점 이상"],
        right=False,
    )
    df["순위"] = df[TOTAL_COLUMN].rank(method="min", ascending=False).astype(int)
    return df, max_difference


def create_charts(df: pd.DataFrame) -> list[Path]:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    overview_path = CHART_DIR / "01_score_overview.png"
    comparison_path = CHART_DIR / "02_component_department.png"
    relationship_path = CHART_DIR / "03_relationship.png"
    position_path = CHART_DIR / "04_position_average.png"

    overall = df[TOTAL_COLUMN]
    band_counts = df["분석구간"].value_counts().reindex(BAND_ORDER, fill_value=0)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), constrained_layout=True)
    sns.histplot(overall, bins=8, kde=True, color=f"#{TEAL}", ax=axes[0])
    axes[0].axvline(overall.mean(), color=f"#{CORAL}", linestyle="--", linewidth=2)
    axes[0].text(
        overall.mean() + 0.3,
        axes[0].get_ylim()[1] * 0.9,
        f"평균 {overall.mean():.2f}",
        color=f"#{CORAL}",
        fontsize=10,
        fontweight="bold",
    )
    axes[0].set_title("가중합계 분포", fontsize=14, fontweight="bold", color=f"#{DARK}")
    axes[0].set_xlabel("가중합계 (점)")
    axes[0].set_ylabel("인원 (명)")

    bars = axes[1].bar(
        band_counts.index,
        band_counts.values,
        color=[f"#{c}" for c in BAND_COLORS],
        width=0.65,
    )
    axes[1].set_title("분석용 점수구간별 인원", fontsize=14, fontweight="bold", color=f"#{DARK}")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("인원 (명)")
    axes[1].tick_params(axis="x", rotation=22)
    for bar, value in zip(bars, band_counts.values):
        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.12,
            f"{value}명",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )
    sns.despine(fig=fig)
    fig.savefig(overview_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    long_scores = df.melt(
        id_vars=["부서"], value_vars=SCORE_COLUMNS, var_name="항목", value_name="점수"
    )
    display_names = {
        "교육점수(10%)": "교육\n(10%)",
        "역량점수(30%)": "역량\n(30%)",
        "업적점수(50%)": "업적\n(50%)",
        "기여점수(10%)": "기여\n(10%)",
    }
    long_scores["항목"] = long_scores["항목"].map(display_names)
    department = (
        df.groupby("부서")[TOTAL_COLUMN].agg(["mean", "count"]).sort_values("mean")
    )

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.3), constrained_layout=True)
    sns.boxplot(
        data=long_scores,
        x="항목",
        y="점수",
        color=f"#{LIGHT_TEAL}",
        linecolor=f"#{TEAL}",
        ax=axes[0],
    )
    sns.stripplot(
        data=long_scores,
        x="항목",
        y="점수",
        color=f"#{NAVY}",
        alpha=0.4,
        size=3,
        ax=axes[0],
    )
    axes[0].set_title("평가항목별 점수 분포", fontsize=14, fontweight="bold", color=f"#{DARK}")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("점수")

    bars = axes[1].barh(
        department.index, department["mean"], color=f"#{TEAL}", alpha=0.9
    )
    axes[1].axvline(overall.mean(), color=f"#{CORAL}", linestyle="--", linewidth=2)
    axes[1].set_xlim(0, 100)
    axes[1].set_title("부서별 평균 가중합계", fontsize=14, fontweight="bold", color=f"#{DARK}")
    axes[1].set_xlabel("평균 점수")
    axes[1].set_ylabel("")
    for bar, mean, count in zip(bars, department["mean"], department["count"]):
        axes[1].text(
            mean + 0.7,
            bar.get_y() + bar.get_height() / 2,
            f"{mean:.2f} ({count}명)",
            va="center",
            fontsize=9.5,
        )
    axes[1].text(
        overall.mean() + 0.5,
        len(department) - 0.15,
        f"전체 평균 {overall.mean():.2f}",
        color=f"#{CORAL}",
        fontsize=9.5,
        fontweight="bold",
    )
    sns.despine(fig=fig)
    fig.savefig(comparison_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    correlations = (
        df[[*SCORE_COLUMNS, TOTAL_COLUMN]]
        .corr()[[TOTAL_COLUMN]]
        .drop(index=TOTAL_COLUMN)
        .rename(index=display_names)
    )
    fig, axes = plt.subplots(1, 2, figsize=(12.3, 4.9), constrained_layout=True)
    sns.heatmap(
        correlations,
        vmin=0,
        vmax=1,
        cmap=sns.light_palette(f"#{TEAL}", as_cmap=True),
        annot=True,
        fmt=".3f",
        linewidths=1,
        cbar=False,
        ax=axes[0],
    )
    axes[0].set_title("항목과 가중합계의 상관계수", fontsize=13, fontweight="bold", color=f"#{DARK}")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("")

    sns.regplot(
        data=df,
        x="업적점수(50%)",
        y=TOTAL_COLUMN,
        scatter_kws={"s": 45, "color": f"#{TEAL}", "alpha": 0.8},
        line_kws={"color": f"#{CORAL}", "linewidth": 2},
        ax=axes[1],
    )
    r_value = correlations.loc["업적\n(50%)", TOTAL_COLUMN]
    axes[1].set_title("업적점수와 가중합계", fontsize=13, fontweight="bold", color=f"#{DARK}")
    axes[1].text(
        0.04,
        0.92,
        f"상관계수 r = {r_value:.3f}",
        transform=axes[1].transAxes,
        color=f"#{CORAL}",
        fontweight="bold",
    )
    sns.despine(fig=fig)
    fig.savefig(relationship_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    position = (
        df.groupby("직급")[TOTAL_COLUMN].agg(["mean", "count"]).sort_values("mean")
    )
    fig, ax = plt.subplots(figsize=(9, 4.4), constrained_layout=True)
    bars = ax.barh(position.index, position["mean"], color=f"#{TEAL}", alpha=0.9)
    ax.axvline(overall.mean(), color=f"#{CORAL}", linestyle="--", linewidth=2)
    ax.set_xlim(0, 100)
    ax.set_title("직급별 평균 가중합계", fontsize=15, fontweight="bold", color=f"#{DARK}")
    ax.set_xlabel("평균 점수")
    ax.set_ylabel("")
    for bar, mean, count in zip(bars, position["mean"], position["count"]):
        ax.text(
            mean + 0.7,
            bar.get_y() + bar.get_height() / 2,
            f"{mean:.2f} ({count}명)",
            va="center",
            fontsize=10,
        )
    ax.text(
        overall.mean() + 0.5,
        len(position) - 0.2,
        f"전체 평균 {overall.mean():.2f}",
        color=f"#{CORAL}",
        fontsize=10,
        fontweight="bold",
    )
    sns.despine(fig=fig)
    fig.savefig(position_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return [overview_path, comparison_path, relationship_path, position_path]


def shade_cell(cell, color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), color)


def set_cell_text(cell, text: str, bold: bool = False, color: str | None = None) -> None:
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(str(text))
    run.bold = bold
    run.font.name = "맑은 고딕"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")
    run.font.size = Pt(9)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def style_table(table, header_color: str = NAVY) -> None:
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for cell in table.rows[0].cells:
        shade_cell(cell, header_color)
        for run in cell.paragraphs[0].runs:
            run.font.color.rgb = RGBColor.from_string(WHITE)
            run.bold = True
            run.font.name = "맑은 고딕"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")
            run.font.size = Pt(9)
    for index, row in enumerate(table.rows[1:], start=1):
        if index % 2 == 0:
            for cell in row.cells:
                shade_cell(cell, "F3F7F8")
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(0)
                for run in paragraph.runs:
                    run.font.name = "맑은 고딕"
                    run._element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")
                    run.font.size = Pt(8.5)


def add_table(document: Document, headers: list[str], rows: list[list[str]]) -> None:
    table = document.add_table(rows=1, cols=len(headers))
    table.autofit = True
    for cell, header in zip(table.rows[0].cells, headers):
        set_cell_text(cell, header, bold=True, color=WHITE)
    for row_data in rows:
        cells = table.add_row().cells
        for cell, value in zip(cells, row_data):
            set_cell_text(cell, value)
    style_table(table)


def set_document_style(document: Document) -> None:
    normal = document.styles["Normal"]
    normal.font.name = "맑은 고딕"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor.from_string(DARK)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.22
    for style_name, size, color in [
        ("Title", 28, NAVY),
        ("Heading 1", 18, NAVY),
        ("Heading 2", 13, TEAL),
    ]:
        style = document.styles[style_name]
        style.font.name = "맑은 고딕"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(13)
        style.paragraph_format.space_after = Pt(7)

    section = document.sections[0]
    section.top_margin = Cm(1.9)
    section.bottom_margin = Cm(1.7)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)

    header = section.header.paragraphs[0]
    header.text = "평가점수 분석 보고서  |  내부 분석용"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.runs[0].font.name = "맑은 고딕"
    header.runs[0].font.size = Pt(8)
    header.runs[0].font.color.rgb = RGBColor.from_string(GRAY)

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("Confidential - Local Only  |  ")
    run.font.name = "맑은 고딕"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(GRAY)
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)


def add_kpi_cards(document: Document, df: pd.DataFrame) -> None:
    overall = df[TOTAL_COLUMN]
    best_department = df.groupby("부서")[TOTAL_COLUMN].mean().idxmax()
    high_count = int((overall >= 90).sum())
    table = document.add_table(rows=2, cols=4)
    table.autofit = True
    labels = ["분석 대상", "평균 가중합계", "표준편차", "90점 이상"]
    values = [
        f"{len(df)}명",
        f"{overall.mean():.2f}점",
        f"{overall.std():.2f}점",
        f"{high_count}명",
    ]
    for cell, label in zip(table.rows[0].cells, labels):
        shade_cell(cell, TEAL)
        set_cell_text(cell, label, bold=True, color=WHITE)
    for cell, value in zip(table.rows[1].cells, values):
        shade_cell(cell, LIGHT_TEAL)
        set_cell_text(cell, value, bold=True, color=NAVY)
        for run in cell.paragraphs[0].runs:
            run.font.size = Pt(15)
    document.add_paragraph(
        f"부서 평균 선두는 {best_department}({df.groupby('부서')[TOTAL_COLUMN].mean().max():.2f}점)입니다.",
        style="Caption",
    )


def add_bullet(document: Document, text: str) -> None:
    document.add_paragraph(text, style="List Bullet")


def start_page(document: Document, page_number: int, title: str) -> None:
    if page_number > 1:
        document.add_page_break()
    heading = document.add_heading(title, level=1)
    heading.paragraph_format.keep_with_next = True
    label = document.add_paragraph(f"PAGE {page_number:02d} / 10")
    label.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    label.paragraph_format.space_after = Pt(8)
    for run in label.runs:
        run.font.name = "맑은 고딕"
        run.font.size = Pt(8)
        run.font.bold = True
        run.font.color.rgb = RGBColor.from_string(TEAL)


def build_report(df: pd.DataFrame, max_difference: float, chart_paths: list[Path]) -> None:
    overall = df[TOTAL_COLUMN]
    component_summary = df[SCORE_COLUMNS].agg(["mean", "median", "std", "min", "max"]).T
    component_summary = component_summary.sort_values("mean", ascending=False)
    department_summary = (
        df.groupby("부서")[TOTAL_COLUMN]
        .agg(인원="count", 평균="mean", 중앙값="median", 최저="min", 최고="max")
        .sort_values("평균", ascending=False)
    )
    position_summary = (
        df.groupby("직급")[TOTAL_COLUMN]
        .agg(인원="count", 평균="mean", 중앙값="median")
        .sort_values("평균", ascending=False)
    )
    band_counts = df["분석구간"].value_counts().reindex(BAND_ORDER, fill_value=0)
    correlation = df[[*SCORE_COLUMNS, TOTAL_COLUMN]].corr()[TOTAL_COLUMN].drop(TOTAL_COLUMN)
    highest_component = component_summary.index[0]
    lowest_component = component_summary.index[-1]
    best_department = department_summary.index[0]
    lowest_department = department_summary.index[-1]
    gap = department_summary.iloc[0]["평균"] - department_summary.iloc[-1]["평균"]
    performance_r, performance_p = pearsonr(df["업적점수(50%)"], overall)

    document = Document()
    set_document_style(document)
    document.core_properties.title = "평가점수 샘플 30명 최종 분석 보고서"
    document.core_properties.subject = "평가점수 통계 분석 및 시각화"
    document.core_properties.author = "Python 분석 자동생성"

    # Page 1: cover
    title = document.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title.add_run("평가점수 샘플 30명\n최종 분석 보고서\n")
    page_marker = title.add_run("10-PAGE REPORT")
    page_marker.font.size = Pt(12)
    page_marker.font.color.rgb = RGBColor.from_string(TEAL)
    subtitle = document.add_paragraph()
    subtitle.add_run("인사평가 가중점수 현황 및 비교 분석").bold = True
    subtitle.runs[0].font.size = Pt(15)
    subtitle.runs[0].font.color.rgb = RGBColor.from_string(TEAL)

    cover_box = document.add_table(rows=4, cols=2)
    cover_box.alignment = WD_TABLE_ALIGNMENT.LEFT
    cover_items = [
        ("분석 대상", f"{len(df)}명 / {df['부서'].nunique()}개 부서"),
        ("원본 파일", INPUT_PATH.name),
        ("분석 기준일", datetime.now().strftime("%Y년 %m월 %d일")),
        ("보안 구분", "내부 분석용 / local-only 저장"),
    ]
    for row, (label, value) in zip(cover_box.rows, cover_items):
        shade_cell(row.cells[0], NAVY)
        shade_cell(row.cells[1], PALE_BLUE)
        set_cell_text(row.cells[0], label, bold=True, color=WHITE)
        set_cell_text(row.cells[1], value, bold=True, color=DARK)
    document.add_paragraph("")
    note = document.add_paragraph()
    note.add_run("주의: ").bold = True
    note.add_run(
        "원본의 '등급(자동)' 값은 모두 비어 있습니다. 본 보고서의 점수구간은 공식 평가등급이 아닌 분석 편의를 위한 구분입니다."
    )
    document.add_paragraph("")
    document.add_paragraph(
        "구성: 핵심 요약, 데이터 검증, 총점 분포, 평가항목, 부서 및 직급 비교, "
        "관계 분석, 점수구간, 개인별 상세결과",
        style="Caption",
    )

    # Page 2: executive summary
    start_page(document, 2, "1. 핵심 요약")
    add_kpi_cards(document, df)
    document.add_paragraph("")
    add_bullet(
        document,
        f"가중합계 평균은 {overall.mean():.2f}점, 중앙값은 {overall.median():.2f}점이며 범위는 {overall.min():.2f}-{overall.max():.2f}점입니다.",
    )
    add_bullet(
        document,
        f"평균이 가장 높은 항목은 {highest_component}({component_summary.loc[highest_component, 'mean']:.2f}점), 가장 낮은 항목은 {lowest_component}({component_summary.loc[lowest_component, 'mean']:.2f}점)입니다.",
    )
    add_bullet(
        document,
        f"부서 평균은 {best_department}이 {department_summary.loc[best_department, '평균']:.2f}점으로 가장 높고, {lowest_department}과의 차이는 {gap:.2f}점입니다.",
    )
    add_bullet(
        document,
        f"가중치가 가장 큰 업적점수(50%)는 가중합계와 강한 양의 관계(r={performance_r:.3f})를 보입니다.",
    )

    document.add_heading("요약 판단", level=2)
    document.add_paragraph(
        "샘플 자료의 총점은 80점대에 가장 많이 모여 있으며, 부서 간 평균 차이는 확인되지만 "
        "인원 수와 직무구성 차이를 통제하지 않은 기술통계임을 전제로 해석해야 합니다."
    )

    # Page 3: data structure and validation
    start_page(document, 3, "2. 데이터 및 분석 기준")
    document.add_paragraph(
        "분석 데이터는 단일 시트에 수록된 30명의 평가자료로, 교육·역량·업적·기여 점수와 가중합계를 포함합니다. "
        "사번과 이름은 상세 결과 확인을 위한 부록에만 사용했습니다."
    )
    add_table(
        document,
        ["항목", "내용"],
        [
            ["평가 항목", "교육 10%, 역량 30%, 업적 50%, 기여 10%"],
            ["가중합계 검증", f"원본 합계와 재계산값의 최대 차이 {max_difference:.2f}점"],
            ["결측치 상태", "분석 필수 점수 및 조직정보 결측치 없음"],
            ["분석용 구간", "90점 이상 / 80-89.99점 / 70-79.99점 / 70점 미만"],
            ["해석 유의사항", "샘플 30명 기준이며 공식 등급판정 또는 인사 의사결정 기준이 아님"],
        ],
    )
    document.add_heading("산식 확인", level=2)
    document.add_paragraph(
        "가중합계 = 교육점수 x 10% + 역량점수 x 30% + 업적점수 x 50% + 기여점수 x 10%"
    )
    document.add_paragraph(
        f"검증 결과 재계산한 가중합계와 원본 값의 최대 차이는 {max_difference:.2f}점이며, "
        "분석 대상 열에서 누락된 값은 발견되지 않았습니다."
    )

    # Page 4: overall distribution
    start_page(document, 4, "3. 가중합계 분포")
    document.add_paragraph(
        f"가중합계는 평균 {overall.mean():.2f}점, 중앙값 {overall.median():.2f}점으로 나타났습니다. "
        f"최저점은 {overall.min():.2f}점, 최고점은 {overall.max():.2f}점입니다."
    )
    document.add_picture(str(chart_paths[0]), width=Inches(6.35))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption = document.add_paragraph("그림 1. 가중합계 분포 및 분석용 점수구간별 인원")
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.style = "Caption"
    add_bullet(
        document,
        f"80-89.99점 구간이 {int(band_counts['80-89.99점'])}명으로 가장 큰 비중을 차지합니다.",
    )
    add_bullet(
        document,
        f"90점 이상은 {int(band_counts['90점 이상'])}명, 70점 미만은 {int(band_counts['70점 미만'])}명입니다.",
    )

    # Page 5: component analysis
    start_page(document, 5, "4. 평가항목별 분석")
    document.add_paragraph(
        "각 항목의 평균과 분산을 함께 보면 특정 항목의 수준뿐 아니라 점수 산포를 확인할 수 있습니다."
    )
    add_table(
        document,
        ["평가 항목", "평균", "중앙값", "표준편차", "최저", "최고"],
        [
            [
                index,
                f"{row['mean']:.2f}",
                f"{row['median']:.2f}",
                f"{row['std']:.2f}",
                f"{row['min']:.2f}",
                f"{row['max']:.2f}",
            ]
            for index, row in component_summary.iterrows()
        ],
    )
    document.add_picture(str(chart_paths[1]), width=Inches(5.7))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption = document.add_paragraph("그림 2. 항목별 점수 분포 및 부서 평균 비교")
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.style = "Caption"

    # Page 6: department comparison
    start_page(document, 6, "5. 부서별 비교")
    document.add_paragraph(
        f"부서 평균은 {best_department}이 {department_summary.loc[best_department, '평균']:.2f}점으로 가장 높으며, "
        f"{lowest_department}과의 평균 차이는 {gap:.2f}점입니다."
    )
    add_table(
        document,
        ["부서", "인원", "평균", "중앙값", "최저", "최고"],
        [
            [
                index,
                f"{int(row['인원'])}명",
                f"{row['평균']:.2f}",
                f"{row['중앙값']:.2f}",
                f"{row['최저']:.2f}",
                f"{row['최고']:.2f}",
            ]
            for index, row in department_summary.iterrows()
        ],
    )
    document.add_heading("해석 유의사항", level=2)
    add_bullet(document, "부서별 인원 수가 다르므로 단순 평균만으로 우열을 확정하지 않습니다.")
    add_bullet(document, "추가 검토 시 직무 난이도, 목표 수준, 평가자 구성 정보를 함께 확인합니다.")

    # Page 7: position comparison
    start_page(document, 7, "6. 직급별 비교")
    add_table(
        document,
        ["직급", "인원", "평균", "중앙값"],
        [
            [index, f"{int(row['인원'])}명", f"{row['평균']:.2f}", f"{row['중앙값']:.2f}"]
            for index, row in position_summary.iterrows()
        ],
    )
    document.add_picture(str(chart_paths[3]), width=Inches(6.1))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption = document.add_paragraph("그림 3. 직급별 평균 가중합계")
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.style = "Caption"
    document.add_paragraph(
        "직급별 차이는 관찰 자료의 현황 요약이며, 각 직급의 역할·평가 기대수준 차이를 반영한 비교는 아닙니다."
    )

    # Page 8: relationships
    start_page(document, 8, "7. 점수 관계 분석")
    document.add_paragraph(
        "가중합계는 각 항목에 부여된 가중치의 영향을 직접 받으므로 상관관계는 성과 원인의 증거가 아니라, "
        "현재 산식에서 총점 변동과 함께 움직이는 정도를 보여 주는 참고 지표입니다."
    )
    add_table(
        document,
        ["항목", "가중합계와 상관계수 (r)", "해석"],
        [
            [
                item,
                f"{value:.3f}",
                "강한 양의 관계" if value >= 0.7 else "중간 양의 관계" if value >= 0.4 else "약한 양의 관계",
            ]
            for item, value in correlation.sort_values(ascending=False).items()
        ],
    )
    document.add_paragraph(
        f"업적점수와 가중합계의 Pearson 상관계수는 r={performance_r:.3f} (p={performance_p:.4f})입니다. "
        "업적점수에 50% 가중치가 적용된 산식 특성상 이 관계는 예상 가능한 결과입니다."
    )
    document.add_picture(str(chart_paths[2]), width=Inches(5.6))
    document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption = document.add_paragraph("그림 4. 항목별 상관계수 및 업적점수-가중합계 관계")
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.style = "Caption"

    # Page 9: bands and detailed appendix (rank 1-15)
    start_page(document, 9, "8. 점수구간 및 개인별 결과 (1/2)")
    add_table(
        document,
        ["분석용 구간", "인원", "비율"],
        [
            [band, f"{count}명", f"{count / len(df) * 100:.1f}%"]
            for band, count in band_counts.items()
        ],
    )
    ranked = df.sort_values([TOTAL_COLUMN, "사번"], ascending=[False, True])
    document.add_heading("개인별 상세 결과: 순위 1-15", level=2)
    add_table(
        document,
        ["순위", "이름", "부서", "가중합계", "분석구간"],
        [
            [
                str(row["순위"]),
                str(row["이름"]),
                str(row["부서"]),
                f"{row[TOTAL_COLUMN]:.2f}",
                str(row["분석구간"]),
            ]
            for _, row in ranked.head(15).iterrows()
        ],
    )

    # Page 10: detailed appendix (rank 16-30) and conclusion
    start_page(document, 10, "9. 개인별 결과 (2/2) 및 결론")
    document.add_paragraph(
        "상세내역은 개인식별정보를 포함하므로 외부 공유 없이 로컬 보관을 전제로 합니다. "
        "원본 파일에 공식 등급값이 제공되지 않았으므로 분석구간은 참고용으로만 사용합니다."
    )
    add_table(
        document,
        ["순위", "이름", "부서", "가중합계", "분석구간"],
        [
            [
                str(row["순위"]),
                str(row["이름"]),
                str(row["부서"]),
                f"{row[TOTAL_COLUMN]:.2f}",
                str(row["분석구간"]),
            ]
            for _, row in ranked.iloc[15:].iterrows()
        ],
    )

    document.add_heading("결론", level=2)
    document.add_paragraph(
        f"전체 평균은 {overall.mean():.2f}점이며 {best_department}이 부서 평균에서 가장 높았습니다. "
        "공식 등급기준과 직무·평가기간 정보가 추가되면 본 분석을 인사 의사결정용 검토자료로 확장할 수 있습니다."
    )
    source = document.add_paragraph()
    source.add_run("출처 및 처리: ").bold = True
    source.add_run(
        f"{INPUT_PATH.name}을 로컬 Windows Python으로 분석하여 {datetime.now().strftime('%Y-%m-%d %H:%M')}에 생성함. "
        "원본 자료와 산출물은 외부 서비스로 전송하지 않음."
    )
    document.save(REPORT_PATH)


def main() -> None:
    configure_plot_style()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df, max_difference = load_and_prepare_data()
    chart_paths = create_charts(df)
    build_report(df, max_difference, chart_paths)
    print(f"INPUT={INPUT_PATH}")
    print(f"REPORT={REPORT_PATH}")
    print(f"ROWS={len(df)}")
    print(f"MEAN={df[TOTAL_COLUMN].mean():.2f}")
    print(f"MAX_CALC_DIFFERENCE={max_difference:.2f}")
    for chart in chart_paths:
        print(f"CHART={chart}")


if __name__ == "__main__":
    main()
