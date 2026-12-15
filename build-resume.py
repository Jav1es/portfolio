#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成甲方科技项目管理版简历：resume.html + resume.pdf。
用法：/usr/bin/python3 build-resume.py
依赖：python3-reportlab、fonts-wqy-zenhei（仅 PDF 需要）。
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TODAY = "2026-12-16"

NAME = "黄家辉"
TITLE = "政府科技项目管理 / 科技项目申报经理"
CONTACT = {
    "city": "广州",
    "phone": "13501519949",
    "email": "1459393754@qq.com",
    "wechat": "13501519949",
    "github": "https://github.com/Jav1es",
    "site": "https://jav1es.github.io/portfolio/",
    "github_text": "github.com/Jav1es",
    "site_text": "jav1es.github.io/portfolio",
}
OBJECTIVE = "甲方科技项目管理（政府科技项目申报 / 科技管理 / 成果转化）主管 / 经理 · 广州 · 已离职，可随时到岗"
SUMMARY = (
    "2021.04–2026.11 从事政府科技项目申报与交付管理（2021.04–2022.06 实习），服务 100+ 家企业、200+ 项目通过，"
    "单年国家级高新技术企业认定最高通过 24 家。熟悉高企认定、专精特新、工程技术研究中心、"
    "企业技术中心、技术改造、研发费用加计扣除等项目的全流程；能从企业侧搭建政策库、"
    "年度申报计划、项目台账、研发费用归集与资质维护机制。兼具 AI 提效实践：自建高企评分"
    "自评系统与申报材料预审流程。"
)
METRICS = [
    ("200+", "项目通过"),
    ("100+", "服务企业"),
    ("24 家", "单年高企认定最高通过"),
    ("1 周", "最快签单到申报"),
]
SKILLS = [
    ("政策研判与年度规划", "国家 / 省 / 市 / 区科技、工信、发改政策；政策库、申报日历、项目匹配与年度计划。"),
    ("项目申报全流程", "需求诊断、可行性分析、申报书编制、合规自查、评审答辩、中期检查、验收归档。"),
    ("研发费用与合规", "研发费用归集、加计扣除、专项资金预算与使用、审计口径。"),
    ("资质维护", "高企、专精特新、工程技术研究中心、企业技术中心、技改等申报、复审与动态管理。"),
    ("跨部门协同", "研发 / 财务 / 业务 / 知识产权联动；政府主管部门、专家、第三方机构沟通。"),
    ("AI 提效与数字化", "高企评分自评 PWA、申报材料预审流程、知识库；数据本地化、过程可复核。"),
]
EXPERIENCE = [
    {
        "company": "广东科友商务集团 / 广州市科运商务信息咨询有限公司",
        "role": "项目主管（项目申报技术咨询师）",
        "period": "2021.04 – 2026.11",
        "points": [
            "2021.04–2022.06 实习，2022.06 毕业后转正式；2026.11 离职。",
            "负责政府科技项目申报与交付全流程，累计服务 100+ 家企业、200+ 项目通过；单年高企认定最高通过 24 家、单年通过项目 60+。",
            "项目覆盖高企认定、专精特新、工程技术研究中心、企业技术中心、技术改造、研发费用加计扣除等；按企业阶段组合申报，制定申报路线与材料清单。",
            "主导需求诊断、可行性分析、材料编制、合规自查、评审答辩、中期检查与验收；最快 1 周完成从签单到申报。",
            "建立项目信息数据库并输出《项目监测报告》，跟踪进度、材料与费用口径，用于方案迭代。",
            "面向客户研发、财务、业务团队做政策解读与申报辅导，推动跨部门资料归集和口径统一。",
            "自建 AI 辅助工具用于内部提效：高企评分自评 PWA、申报材料预审流程、知识库；客户数据脱敏处理。",
        ],
    }
]
PROJECTS = [
    {
        "name": "高企认定端到端交付",
        "role": "项目负责人",
        "bullets": [
            "从企业诊断、研发项目与知识产权梳理、费用口径，到申报书编制、合规自查、现场辅导与评审跟踪，负责全流程交付。",
            "结果：单年国家级高新技术企业认定最高通过 24 家，最快 1 周完成从签单到申报。",
            "客户名称与年度数据已脱敏。",
        ],
    },
    {
        "name": "研发费用与平台资质组合申报",
        "role": "项目负责人",
        "bullets": [
            "覆盖省专精特新、工程技术研究中心、企业技术中心、技术改造、研发费用加计扣除等；按企业不同阶段组合申报，降低对单一项目的依赖。",
            "参与立项可研、材料组织、研发费用归集口径与验收跟进；沉淀项目台账和监测报告。",
            "服务企业 100+ 家，覆盖建筑、网络科技、AI、新材料新能源、光伏、新能源汽车、农林牧渔等行业。",
        ],
    },
    {
        "name": "AI 提效：高企自评与材料预审",
        "role": "自建工具与演示",
        "bullets": [
            "自建高企认定评分自评系统（离线 PWA）：保守 / 乐观双口径，规则与代码解耦，数据不出本机。",
            "验证「AI 先做一遍、人工只审异常」的申报材料预审流程：分类抽取、草稿生成、人工复核；自建 demo，非客户生产交付。",
            "项目地址：github.com/Jav1es/hitech-score；技术附录：jav1es.github.io/portfolio/works.html。",
        ],
    },
]
PLAN = [
    ("30 天 · 盘点与建账", "盘清政策清单、资质台账、在研项目与研发费用口径；建立政策库、项目台账与问题清单，输出年度申报机会表。"),
    ("60 天 · 建机制", "定立项、过程、验收模板；联动研发、财务、业务建立固定协同节奏和责任人，形成申报日历。"),
    ("90 天 · 跑一轮", "选 1–2 个近期项目完整跑一遍；用 AI 预审和知识库沉淀模板，复盘后调整年度计划。"),
]
EDUCATION = [
    {
        "school": "广东邮电职业技术学院",
        "major": "计算机应用技术（大专）",
        "period": "2019.09 – 2022.06",
        "note": "本科（自考）在读，预计 2027 年毕业。",
    }
]
CERTS_HELD = [
    "计算机中级（计算机技术与软件专业技术资格）",
    "全国计算机应用技术证书",
    "办公自动化应用师",
]
CERTS_PREP = ["信息系统项目管理师（软考高级）", "PMP"]

# ------------------------------------------------------------------ HTML
def e(s):
    return html.escape(str(s or ""))


def html_bullets(items, cls=""):
    return '<ul%s>%s</ul>' % ((' class="%s"' % cls) if cls else "", "".join("<li>%s</li>" % e(x) for x in items))


def build_html():
    contact = (
        '<span>%s</span>'
        '<span><a href="mailto:%s">%s</a></span>'
        '<span>%s</span>'
        '<span>微信 %s</span>'
        '<span><a href="%s" target="_blank" rel="noopener">%s</a></span>'
        '<span><a href="%s" target="_blank" rel="noopener">%s</a></span>'
    ) % (
        e(CONTACT["city"]), e(CONTACT["email"]), e(CONTACT["email"]),
        e(CONTACT["phone"]), e(CONTACT["wechat"]),
        CONTACT["github"], e(CONTACT["github_text"]), CONTACT["site"], e(CONTACT["site_text"]),
    )
    metrics = "".join('<div><b>%s</b><span>%s</span></div>' % (e(v), e(k)) for v, k in METRICS)
    skills = "".join(
        '<div class="rv-skill-row"><dt>%s</dt><dd>%s</dd></div>' % (e(k), e(v))
        for k, v in SKILLS
    )
    exp = "".join(
        '<div class="rv-exp">'
        '<div class="rv-exp-head"><b>%s</b><time>%s</time></div>'
        '<div class="rv-exp-role">%s</div>%s</div>' % (
            e(x["company"]), e(x["period"]), e(x["role"]), html_bullets(x["points"])
        )
        for x in EXPERIENCE
    )
    projects = "".join(
        '<div class="rv-proj">'
        '<div class="rv-proj-head"><b>%s</b><span>%s</span></div>%s</div>' % (
            e(p["name"]), e(p["role"]), html_bullets(p["bullets"])
        )
        for p in PROJECTS
    )
    plan = "".join(
        '<li><b>%s：</b>%s</li>' % (e(k), e(v)) for k, v in PLAN
    )
    edu = "".join(
        '<div class="rv-edu"><time>%s</time><b>%s</b> <span>%s</span><br><span>%s</span></div>' % (
            e(x["period"]), e(x["school"]), e(x["major"]), e(x["note"])
        )
        for x in EDUCATION
    )
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>黄家辉 · 简历 | 政府科技项目管理</title>
<meta name="description" content="黄家辉的简历：政府科技项目管理 / 科技项目申报经理。2021.04–2026.11，服务 100+ 企业、200+ 项目通过。求职甲方科技项目管理主管 / 经理。">
<meta name="author" content="黄家辉">
<link rel="icon" type="image/svg+xml" href="./favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="./favicon.png">
<link rel="stylesheet" href="./styles.css">
<link rel="stylesheet" href="./resume.css">
<link rel="stylesheet" href="./resume-biz.css">
</head>
<body class="resume-page">
<div class="resume-bar no-print">
  <a class="resume-bar__back" href="./index.html">← 返回首页</a>
  <div class="resume-bar__actions">
    <a class="btn btn-primary" id="btn-download" href="./resume.pdf" download>下载 PDF 简历</a>
    <button type="button" class="btn btn-ghost" id="btn-print" onclick="window.print()">打印为 PDF</button>
  </div>
</div>
<main class="a4" id="resume-root">
  <header class="rv-head">
    <div class="rv-name">{e(NAME)}</div>
    <div class="rv-title">{e(TITLE)}</div>
    <div class="rv-contact">{contact}</div>
  </header>
  <p class="rv-objective"><b>求职意向：</b>{e(OBJECTIVE)}</p>
  <p class="rv-summary">{e(SUMMARY)}</p>
  <div class="rv-metrics rv-metrics--4">{metrics}</div>

  <section class="rv-sec"><h2>核心能力</h2><dl class="rv-skills">{skills}</dl></section>
  <section class="rv-sec"><h2>工作经历</h2>{exp}</section>
  <section class="rv-sec"><h2>代表项目</h2>{projects}</section>
  <section class="rv-sec rv-sec--pagebreak"><h2>入职 90 天工作设想</h2><p class="rv-cert">方法设计，非在职实绩；到岗后按公司实际情况调整。</p><ul class="rv-plan">{plan}</ul></section>
  <section class="rv-sec"><h2>教育背景</h2>{edu}</section>
  <section class="rv-sec"><h2>证书</h2><p class="rv-cert"><b>已取得：</b>{e('、'.join(CERTS_HELD))}<br><b>备考中：</b>{e('、'.join(CERTS_PREP))}</p></section>
  <div class="rv-endnote">
    <p class="rv-updated">更新于 {TODAY}</p>
    <p class="rv-foot">客户名称与年度数据已脱敏；AI 工具为自建演示，非企业生产交付。</p>
  </div>
</main>
</body>
</html>
"""
    (ROOT / "resume.html").write_text(doc, encoding="utf-8")
    print("wrote resume.html")


# ------------------------------------------------------------------ PDF
def build_pdf():
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import mm
        from reportlab.lib import colors
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.enums import TA_LEFT, TA_RIGHT
        from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                        HRFlowable, KeepTogether, PageBreak)
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfbase.pdfmetrics import registerFontFamily
    except Exception as exc:
        print("PDF skipped:", exc)
        return

    font_path = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
    pdfmetrics.registerFont(TTFont("WQY", font_path, subfontIndex=0))
    registerFontFamily("WQY", normal="WQY", bold="WQY", italic="WQY", boldItalic="WQY")

    blue = colors.HexColor("#1d4ed8")
    gray = colors.HexColor("#555555")
    black = colors.HexColor("#111111")
    light = colors.HexColor("#e5e7eb")

    name_s = ParagraphStyle("name", fontName="WQY", fontSize=24, leading=28, textColor=black)
    title_s = ParagraphStyle("title", fontName="WQY", fontSize=12.5, leading=17, textColor=blue)
    contact_s = ParagraphStyle("contact", fontName="WQY", fontSize=8.8, leading=13, textColor=gray)
    obj_s = ParagraphStyle("obj", fontName="WQY", fontSize=9.3, leading=14, textColor=colors.HexColor("#1e3a8a"),
                           backColor=colors.HexColor("#eff6ff"), borderColor=colors.HexColor("#bfdbfe"),
                           borderWidth=0.6, borderPadding=6, spaceBefore=4, spaceAfter=5)
    summary_s = ParagraphStyle("summary", fontName="WQY", fontSize=9.4, leading=14.2, textColor=colors.HexColor("#222222"),
                               backColor=colors.HexColor("#f6f8fb"), borderColor=colors.HexColor("#2563eb"),
                               borderWidth=0, leftIndent=4, borderPadding=6, spaceAfter=6)
    h2_s = ParagraphStyle("h2", fontName="WQY", fontSize=11.4, leading=14, textColor=black, spaceBefore=5)
    body_s = ParagraphStyle("body", fontName="WQY", fontSize=9.3, leading=14.0, textColor=colors.HexColor("#222222"))
    bullet_s = ParagraphStyle("bullet", parent=body_s, leftIndent=11, bulletIndent=0, spaceAfter=1.5)
    skill_s = ParagraphStyle("skill", parent=body_s, fontSize=9.1, leading=13.6, spaceAfter=2)
    role_s = ParagraphStyle("role", fontName="WQY", fontSize=9.6, leading=13, textColor=blue)
    small_s = ParagraphStyle("small", fontName="WQY", fontSize=8.8, leading=12.5, textColor=gray)
    foot_s = ParagraphStyle("foot", fontName="WQY", fontSize=7.8, leading=11, textColor=gray)
    metric_num_s = ParagraphStyle("mn", fontName="WQY", fontSize=14, leading=18, alignment=1, textColor=black)
    metric_lbl_s = ParagraphStyle("ml", fontName="WQY", fontSize=7.8, leading=10, alignment=1, textColor=gray)

    story = []
    story.append(Paragraph(e(NAME), name_s))
    story.append(Spacer(1, 2))
    story.append(Paragraph(e(TITLE), title_s))
    contact_pdf = "　".join([
        e(CONTACT["city"]),
        '<link href="mailto:%s">%s</link>' % (e(CONTACT["email"]), e(CONTACT["email"])),
        e(CONTACT["phone"]),
        "微信 %s" % e(CONTACT["wechat"]),
        '<link href="%s">%s</link>' % (e(CONTACT["github"]), e(CONTACT["github_text"])),
        '<link href="%s">%s</link>' % (e(CONTACT["site"]), e(CONTACT["site_text"])),
    ])
    story.append(Spacer(1, 3))
    story.append(Paragraph(contact_pdf, contact_s))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.2, color=black, spaceBefore=2, spaceAfter=5))
    story.append(Paragraph("<b>求职意向：</b>" + e(OBJECTIVE), obj_s))
    story.append(Paragraph(e(SUMMARY), summary_s))

    # metrics table
    mdata = [
        [Paragraph(e(v), metric_num_s) for v, _ in METRICS],
        [Paragraph(e(k), metric_lbl_s) for _, k in METRICS],
    ]
    mt = Table(mdata, colWidths=[45*mm]*4)
    mt.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.6, light),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, light),
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(mt)

    def section(title):
        story.append(Spacer(1, 2))
        story.append(Paragraph(e(title), h2_s))
        story.append(HRFlowable(width="100%", thickness=0.6, color=black, spaceBefore=0, spaceAfter=4))

    section("核心能力")
    for k, v in SKILLS:
        story.append(Paragraph("<b>%s：</b>%s" % (e(k), e(v)), skill_s))

    section("工作经历")
    for x in EXPERIENCE:
        head = Table([[Paragraph("<b>%s</b>" % e(x["company"]), body_s),
                       Paragraph(e(x["period"]), ParagraphStyle("r", parent=small_s, alignment=TA_RIGHT))]],
                     colWidths=[125*mm, 42*mm])
        head.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                                  ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                  ("TOPPADDING", (0, 0), (-1, -1), 0),
                                  ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        story.append(head)
        story.append(Paragraph(e(x["role"]), role_s))
        for p in x["points"]:
            story.append(Paragraph(e(p), bullet_s, bulletText="•"))

    section("代表项目")
    for p in PROJECTS:
        head = Table([[Paragraph("<b>%s</b>" % e(p["name"]), body_s),
                       Paragraph(e(p["role"]), ParagraphStyle("r2", parent=small_s, alignment=TA_RIGHT))]],
                     colWidths=[125*mm, 42*mm])
        head.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                                  ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                  ("TOPPADDING", (0, 0), (-1, -1), 0),
                                  ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        story.append(KeepTogether([head] + [Paragraph(e(b), bullet_s, bulletText="•") for b in p["bullets"]]))

    story.append(PageBreak())
    section("入职 90 天工作设想")
    story.append(Paragraph("方法设计，非在职实绩；到岗后按公司实际情况调整。", small_s))
    for k, v in PLAN:
        story.append(Paragraph("<b>%s：</b>%s" % (e(k), e(v)), bullet_s, bulletText="•"))

    section("教育背景")
    for x in EDUCATION:
        story.append(Paragraph("<b>%s</b> %s　%s" % (e(x["school"]), e(x["major"]), e(x["period"])), body_s))
        story.append(Paragraph(e(x["note"]), small_s))

    section("证书")
    story.append(Paragraph("<b>已取得：</b>" + e("、".join(CERTS_HELD)), body_s))
    story.append(Paragraph("<b>备考中：</b>" + e("、".join(CERTS_PREP)), body_s))

    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=0.4, color=light, spaceBefore=0, spaceAfter=3))
    story.append(Paragraph("更新于 %s · 客户名称与年度数据已脱敏 · AI 工具为自建演示，非企业生产交付" % TODAY, foot_s))

    doc = SimpleDocTemplate(
        str(ROOT / "resume.pdf"), pagesize=A4,
        leftMargin=14*mm, rightMargin=14*mm, topMargin=13*mm, bottomMargin=12*mm,
        title="黄家辉 · 政府科技项目管理", author=NAME,
    )
    doc.build(story)
    print("wrote resume.pdf")


if __name__ == "__main__":
    build_html()
    build_pdf()
