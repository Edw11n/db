import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def add_header_styled(doc, text, level=1):
    h = doc.add_heading(level=level)
    run = h.add_run(text)
    run.font.name = 'Calibri'
    if level == 1:
        run.font.size = Pt(17)
        run.font.bold = True
        run.font.color.rgb = RGBColor(30, 58, 138) # Navy #1E3A8A
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
    elif level == 2:
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(37, 99, 235) # Blue #2563EB
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(4)
    elif level == 3:
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42) # Slate #0F172A
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(2)
    return h

def add_styled_paragraph(doc, text="", bold_prefix=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Calibri'
        r_bold.font.size = Pt(11)
        r_bold.font.bold = True
        r_bold.font.color.rgb = RGBColor(30, 41, 59)
    if text:
        r_text = p.add_run(text)
        r_text.font.name = 'Calibri'
        r_text.font.size = Pt(11)
        r_text.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Calibri'
        r_bold.font.size = Pt(10.5)
        r_bold.font.bold = True
        r_bold.font.color.rgb = RGBColor(30, 41, 59)
    r_text = p.add_run(text)
    r_text.font.name = 'Calibri'
    r_text.font.size = Pt(10.5)
    r_text.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_callout(doc, text, bold_title="NOTA:"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="2563EB"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(2)
    r_b = p.add_run(bold_title + " ")
    r_b.font.name = 'Calibri'
    r_b.font.bold = True
    r_b.font.color.rgb = RGBColor(37, 99, 235)
    r_t = p.add_run(text)
    r_t.font.name = 'Calibri'
    r_t.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_image_box(doc, img_path, caption_text):
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run()
        run.add_picture(img_path, width=Inches(6.0))
        
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_before = Pt(2)
        cap.paragraph_format.space_after = Pt(10)
        c_run = cap.add_run(caption_text)
        c_run.font.name = 'Calibri'
        c_run.font.size = Pt(9.5)
        c_run.font.italic = True
        c_run.font.color.rgb = RGBColor(100, 116, 139)

def format_table(tbl, col_widths, headers, rows_data):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Format Header
    hdr_row = tbl.rows[0]
    for i, h_text in enumerate(headers):
        cell = hdr_row.cells[i]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(h_text)
        run.font.name = 'Calibri'
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
    
    # Rows
    for r_idx, row_values in enumerate(rows_data):
        row = tbl.add_row()
        fill_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_values):
            cell = row.cells[c_idx]
            set_cell_background(cell, fill_color)
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(val)
            run.font.name = 'Calibri'
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(30, 41, 59)
            if c_idx == 0:
                run.font.bold = True
                
    # Widths & Borders
    for row in tbl.rows:
        for idx, width in enumerate(col_widths):
            row.cells[idx].width = Inches(width)
            tcPr = row.cells[idx]._tc.get_or_add_tcPr()
            borders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                f'<w:left w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                f'<w:right w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
                f'</w:tcBorders>'
            )
            tcPr.append(borders)
    doc_p = tbl._element.getparent()

def generate_report():
    doc = Document()
    
    # Page Setup: Letter, 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
    # Title Block
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    t_run = title_p.add_run("INFORME TÉCNICO DE IMPLEMENTACIÓN")
    t_run.font.name = 'Calibri'
    t_run.font.size = Pt(22)
    t_run.font.bold = True
    t_run.font.color.rgb = RGBColor(30, 58, 138)
    
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(14)
    s_run = sub_p.add_run("Adaptación de Scrum a Trunk-Based Development y Planificación Incremental (Talleres 3 y 4)")
    s_run.font.name = 'Calibri'
    s_run.font.size = Pt(13)
    s_run.font.color.rgb = RGBColor(100, 116, 139)
    
    # Metadata Table
    meta_tbl = doc.add_table(rows=4, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Proyecto / Repositorio:", "Calculadora DevOps Seed Repo (github.com/Edw11n/db)"),
        ("Autor / Líder Técnico:", "Edwin Bravo"),
        ("Tablero Interactivo Miro:", "https://miro.com/app/board/uXjVHhhVt8A=/"),
        ("Fecha de Documentación:", "26 de septiembre de 2026")
    ]
    for idx, (k, v) in enumerate(meta_data):
        c1, c2 = meta_tbl.rows[idx].cells[0], meta_tbl.rows[idx].cells[1]
        set_cell_background(c1, "F1F5F9")
        set_cell_background(c2, "F8FAFC")
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c2, top=60, bottom=60, left=100, right=100)
        c1.width = Inches(2.2)
        c2.width = Inches(4.3)
        p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(k)
        r1.font.bold = True
        r1.font.size = Pt(10)
        r1.font.color.rgb = RGBColor(30, 41, 59)
        r2 = p2.add_run(v)
        r2.font.size = Pt(10)
        r2.font.color.rgb = RGBColor(51, 65, 85)
        
    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    
    # 1. Resumen Ejecutivo
    add_header_styled(doc, "1. Resumen Ejecutivo", level=1)
    add_styled_paragraph(doc, 
        "El presente informe consolida la ejecución práctica e interactiva de los Talleres 3 y 4 del diplomado "
        "DevOps, aplicados directamente sobre el repositorio real de la calculadora (Edw11n/db) y estructurados "
        "visualmente en el tablero digital de Miro mediante la integración automatizada del MCP de Composio.")
    add_styled_paragraph(doc,
        "La sesión abordó la transformación metodológica desde un esquema clásico de desarrollo en ramas largas "
        "hacia Trunk-Based Development (TBD) y Despliegue Continuo (CD), resolviendo la fricción existente en el pipeline "
        "y estableciendo un flujo disciplinado de micro-commits protegidos por Feature Flags (ConfigCat).")

    add_callout(doc,
        "Objetivo Central: Garantizar que la rama 'main' esté permanentemente verde y desplegable a producción "
        "mediante la reducción drástica del tamaño de lote (batch size), la automatización del pipeline en GitHub Actions "
        "y el desacoplamiento entre despliegue técnico y liberación al usuario final.",
        bold_title="PROPÓSITO DEL PROCESO:")

    # 2. Vista General Miro
    add_header_styled(doc, "2. Estructura Global del Tablero en Miro", level=1)
    add_styled_paragraph(doc,
        "Se construyeron 7 marcos (frames) modulares en el espacio de trabajo de Miro, organizando el flujo metodológico "
        "de diagnóstico, roles, artefactos, backlog, sliceado, planificación y playbook:")
    
    img_overview = r"C:\Users\Edwin\.gemini\antigravity-ide\brain\4f04f8f5-659f-44e0-a548-d5c98adc7203\miro_board_final_overview_1790455872278.png"
    add_image_box(doc, img_overview, "Figura 1: Vista panorámica de los 7 marcos generados en el tablero de Miro.")

    # 3. Diagnóstico del Flujo Actual (Taller 3)
    add_header_styled(doc, "3. Diagnóstico del Flujo Actual (Taller 3 - Punto de Inflexión 1)", level=1)
    add_styled_paragraph(doc,
        "El análisis técnico de la infraestructura del proyecto reveló una cadena de valor compuesta por: "
        "Commit Local ➔ PR Atómico ➔ CI (Pytest + Ruff) ➔ Code Review ➔ Merge a main ➔ Docker Image (GHCR) ➔ Deploy Vercel.")
    
    img_frame1 = r"C:\Users\Edwin\.gemini\antigravity-ide\brain\4f04f8f5-659f-44e0-a548-d5c98adc7203\miro_frame1_flujo_diagnostico_1790454628619.png"
    add_image_box(doc, img_frame1, "Figura 2: Frame 1 — Diagnóstico del Flujo Actual y Semáforo de Fricciones en Miro.")

    add_header_styled(doc, "3.1. Evaluación con Técnica del Semáforo", level=2)
    add_bullet(doc, "Pipeline de GitHub Actions (ci.yaml) completamente automatizado con Python 3.11, Ruff linter y Pytest.", bold_prefix="🟢 Lo que ya funciona bien: ")
    add_bullet(doc, "Construcción y publicación automática de imágenes Docker hacia GitHub Container Registry (ghcr.io/edw11n/db:latest).", bold_prefix="🟢 Lo que ya funciona bien: ")
    add_bullet(doc, "Despliegue continuo instantáneo en Vercel para el frontend web.", bold_prefix="🟢 Lo que ya funciona bien: ")
    add_bullet(doc, "Tiempos de espera en revisiones de código (Code Review) cuando los cambios son extensos.", bold_prefix="🟡 Lo que genera fricción: ")
    add_bullet(doc, "Validación manual previa al merge debido a la ausencia de banderas de características en frontend.", bold_prefix="🟡 Lo que genera fricción: ")
    add_bullet(doc, "Riesgo de divergencia y merge conflicts dolorosos si una rama vive más de 24 horas.", bold_prefix="🟡 Lo que genera fricción: ")
    add_bullet(doc, "Miedo a romper 'main' al integrar código incompleto sin la protección de un Feature Flag.", bold_prefix="🔴 Lo que rompe el flujo / genera miedo: ")
    add_bullet(doc, "Despliegue de funciones a medio terminar que quedan expuestas sin control a los usuarios finales.", bold_prefix="🔴 Lo que rompe el flujo / genera miedo: ")

    add_header_styled(doc, "3.2. Preguntas de Cierre del Diagnóstico", level=2)
    add_bullet(doc, "Menos de 24 horas. En Trunk-Based Development, las ramas deben cerrarse e integrarse el mismo día de su apertura.", bold_prefix="¿Cuánto tiempo debe vivir una rama?: ")
    add_bullet(doc, "Diariamente, múltiples veces al día a través de micro-commits y PRs de revisión ágil.", bold_prefix="¿Qué tan seguido integramos a main?: ")
    add_bullet(doc, "Sí. Cada commit en main debe ser apto para producción inmediatamente, apoyándose en toggles apagados.", bold_prefix="¿El DoD incluye 'desplegable'?: ")

    # 4. Roles y Ceremonias Adaptados
    add_header_styled(doc, "4. Adaptación de Roles, Artefactos y Ceremonias a TBD", level=1)
    add_styled_paragraph(doc,
        "La integración continua exige redefinir responsabilidades para evitar que el proceso ágil tradicional "
        "se convierta en un obstáculo para el despliegue:")
    
    add_header_styled(doc, "4.1. Roles Adaptados y Compromisos", level=2)
    add_bullet(doc, "Prioriza por valor, riesgo y tamaño de lote. Define el rollout de Feature Flags en ConfigCat (0% -> 10% -> 100%). Compromiso: 'Escribiré historias sliceadas para <= 1 día con plan de toggle explícito'.", bold_prefix="Product Owner (PO): ")
    add_bullet(doc, "Responsabilidad colectiva de main siempre verde. Ownership total del pipeline CI/CD (Ruff + Pytest + Docker). Compromiso: 'Integraré al menos una vez al día a main y resolveré fallos de CI de inmediato'.", bold_prefix="Developers: ")
    add_bullet(doc, "Facilita la disciplina de integración continua y elimina cuellos de botella en PRs. Compromiso: 'Mediré el Lead Time hacia producción y el tiempo de vida de los PRs'.", bold_prefix="Scrum Master (SM): ")

    add_header_styled(doc, "4.2. Matriz de Adaptación de Artefactos y Ceremonias", level=2)
    tbl_ceremonias = doc.add_table(rows=1, cols=3)
    headers_cerem = ["Elemento / Ceremonia", "Versión Clásica", "Adaptación TBD + Continuous Deployment"]
    rows_cerem = [
        ["Product Backlog", "Lista priorizada de historias grandes", "Historias sliceadas (<= 1 día) + Feature Toggle + AC en producción"],
        ["Sprint Backlog", "Trabajo fijo planificado para el sprint", "Flujo continuo de incrementos ordenados para integración diaria a main"],
        ["Incremento", "Paquete entregable al final del sprint", "Cualquier commit en main que pase CI es un Incremento potencial"],
        ["Daily Scrum", "¿Qué hice? ¿Qué haré? Impedimentos", "¿Qué voy a integrar hoy a main y qué requiero para que sea seguro?"],
        ["Sprint Review", "Demostración de features en local/staging", "Demostración en vivo en producción activando toggles + telemetría real"],
        ["Sprint Retrospective", "Mejora general de procesos del equipo", "Optimización de Lead Time, salud del pipeline CI y disciplina TBD"]
    ]
    format_table(tbl_ceremonias, [1.5, 2.3, 2.7], headers_cerem, rows_cerem)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 5. Diagnóstico del Backlog y Re-Sliceado Vertical (Taller 4)
    add_header_styled(doc, "5. Diagnóstico del Backlog y Re-Sliceado Vertical (Taller 4 - Punto de Inflexión 2)", level=1)
    add_styled_paragraph(doc,
        "En el Taller 4 se procedió a auditar las 3 historias de usuario oficiales creadas en el repositorio (Issues #1, #2 y #3) "
        "conforme a los 4 criterios de viabilidad para TBD:")
    
    img_frame4_5 = r"C:\Users\Edwin\.gemini\antigravity-ide\brain\4f04f8f5-659f-44e0-a548-d5c98adc7203\miro_frame4_5_backlog_sliceado_1790454860077.png"
    add_image_box(doc, img_frame4_5, "Figura 3: Frames 4 y 5 — Evaluación del Backlog y Re-Sliceado Vertical en Miro.")

    add_header_styled(doc, "5.1. Matriz de Evaluación de las Historias Actuales", level=2)
    tbl_backlog = doc.add_table(rows=1, cols=6)
    headers_backlog = ["Historia / Issue", "Tamaño (<= 1d)", "Verticalidad", "Feature Toggle", "Validación Prod", "Veredicto"]
    rows_backlog = [
        ["#1 Resta Backend", "🟢 (2h)", "🟡 Base técnica", "🟢 ConfigCat 0%", "🟢 CI + ConfigCat", "✅ Lista para TBD (Día 1)"],
        ["#2 Resta Frontend", "🟢 (3h)", "🟢 Valor grupo beta", "🟢 Rollout 10%", "🟢 Vercel Producción", "✅ Lista para TBD (Día 2)"],
        ["#3 Multi, Div, Historial", "🔴 (> 3 días)", "🟢 Suite completa", "🟢 Rollout 100%", "🟢 Fase 1 DoD", "⚠️ REQUIERE RE-SLICEADO"]
    ]
    format_table(tbl_backlog, [1.4, 0.9, 1.1, 1.1, 1.0, 1.0], headers_backlog, rows_backlog)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    add_header_styled(doc, "5.2. Re-Sliceado Vertical de la Historia #3", level=2)
    add_styled_paragraph(doc,
        "La Historia #3 representaba un lote monolítico de alto riesgo. Se aplicó la técnica de división vertical "
        "para transformarla en 4 incrementos independientes que cumplen la regla de entrega diaria:")
    add_bullet(doc, "Implementación de multiplicacion(a, b) y division(a, b) con manejo de división entre cero y tests unitarios. Toggle 'advanced_math' en 0% (off). Tiempo estimado: 2 horas.", bold_prefix="Incremento 3.1 (Multiplicación y División Backend): ")
    add_bullet(doc, "Incorporación de botones y selectores en index.html y handlers en script.js. Toggle 'advanced_math' elevado al 25% para pruebas internas. Tiempo estimado: 3 horas.", bold_prefix="Incremento 3.2 (UI Operaciones Avanzadas): ")
    add_bullet(doc, "Desarrollo del componente visual para registrar y listar los últimos cálculos realizados. Toggle 'calculation_history' al 50%. Tiempo estimado: 4 horas.", bold_prefix="Incremento 3.3 (Módulo de Historial en UI): ")
    add_bullet(doc, "Subir todos los flags a 100% de audiencia y remover condicionales obsoletos en el código fuente. Cumplimiento integral del DoD. Tiempo estimado: 1 hora.", bold_prefix="Incremento 3.4 (Rollout 100% y Limpieza de Flags): ")

    # 6. Sprint Planning e Integración Diaria
    add_header_styled(doc, "6. Sprint Planning y Tablero de Integración Diaria (Taller 4 - Punto de Inflexión 3)", level=1)
    add_styled_paragraph(doc,
        "En lugar de un Sprint Backlog estático que acumula trabajo para el último día, se diseñó un tablero orientado "
        "al flujo diario con un Sprint Goal protegido:")
    
    img_frame6 = r"C:\Users\Edwin\.gemini\antigravity-ide\brain\4f04f8f5-659f-44e0-a548-d5c98adc7203\miro_frame6_sprint_planning_1790454972829.png"
    add_image_box(doc, img_frame6, "Figura 4: Frame 6 — Tablero de Integración Diaria (Días 1-2, 3-4, 5+) en Miro.")

    add_callout(doc,
        "\"Al final del sprint, la calculadora tendrá soporte para las 4 operaciones aritméticas básicas (suma, resta, "
        "multiplicación, división) e historial desplegados en producción, con liberación controlada vía ConfigCat y "
        "cero regresiones en la rama main.\"",
        bold_title="SPRINT GOAL ORIENTADO A FLUJO:")

    add_header_styled(doc, "6.1. Cronograma de Integración Diaria", level=2)
    add_bullet(doc, "Día 1: Integración del Issue #1 (método resta() en main.py y tests unitarios) con toggle al 0%. Día 2: Integración del Issue #2 (UI en frontend) con rollout al 10% en Vercel.", bold_prefix="Día 1 - 2 (Fundación Aritmética y Rollout Interno): ")
    add_bullet(doc, "Día 3: Integración del Incremento 3.1 (multiplicación y división backend + tests). Día 4: Integración del Incremento 3.2 (UI multi/div con toggle al 25%).", bold_prefix="Día 3 - 4 (Operaciones Avanzadas): ")
    add_bullet(doc, "Día 5: Integración del Incremento 3.3 (historial con toggle al 50%). Día 5+: Incremento 3.4 (activación al 100% y retiro de flags). Cierre con Sprint Review y Retrospectiva.", bold_prefix="Día 5+ (Historial, Release al 100% y DoD): ")

    # 7. Scrum + TBD Playbook
    add_header_styled(doc, "7. Scrum + TBD Playbook (Artefacto Vivo - Punto de Inflexión 4)", level=1)
    add_styled_paragraph(doc,
        "Como resultado de ambos talleres, se formalizó el Playbook de ingeniería que regirá el ciclo de vida del desarrollo:")
    
    img_frame7 = r"C:\Users\Edwin\.gemini\antigravity-ide\brain\4f04f8f5-659f-44e0-a548-d5c98adc7203\miro_frame7_playbook_1790455482314.png"
    add_image_box(doc, img_frame7, "Figura 5: Frame 7 — Playbook de Gobernanza TBD, DoR y DoD en Miro.")

    add_header_styled(doc, "7.1. Los 5 Principios de Oro de TBD", level=2)
    add_bullet(doc, "Cada commit en la rama main debe ser apto para producción inmediatamente.", bold_prefix="1. Main Siempre Releasable: ")
    add_bullet(doc, "Las ramas viven menos de 24 horas; integración continua y disciplinada.", bold_prefix="2. Integración Diaria: ")
    add_bullet(doc, "El despliegue a infraestructura está desacoplado del lanzamiento mediante Feature Flags (ConfigCat).", bold_prefix="3. Deploy != Release: ")
    add_bullet(doc, "Ruff y Pytest sin fallos. Si el pipeline falla, la corrección es prioridad #1 de todo el equipo.", bold_prefix="4. CI Verde Sagrado: ")
    add_bullet(doc, "Historias pequeñas de valor de punta a punta que reducen drásticamente el tamaño del lote.", bold_prefix="5. Sliceado Vertical: ")

    add_header_styled(doc, "7.2. Definition of Ready (DoR) - Criterios de Entrada", level=2)
    add_bullet(doc, "La historia debe estar dimensionada para integrarse a main en <= 1 jornada laboral.", bold_prefix="DoR 1 (Tamaño): ")
    add_bullet(doc, "Nombre y estrategia de Feature Toggle definidos en ConfigCat con estado inicial apagado (0%).", bold_prefix="DoR 2 (Feature Toggle): ")
    add_bullet(doc, "Criterios de Aceptación verificables directamente una vez desplegado en producción.", bold_prefix="DoR 3 (Validación en Prod): ")
    add_bullet(doc, "Sin dependencias bloqueantes externas que impidan el flujo continuo hacia main.", bold_prefix="DoR 4 (Sin Bloqueos): ")

    add_header_styled(doc, "7.3. Definition of Done (DoD) - Criterios de Salida", level=2)
    add_bullet(doc, "Código integrado en rama main pasando 100% de la suite de pruebas unitarias (Pytest).", bold_prefix="DoD 1 (Main Verde): ")
    add_bullet(doc, "Linter Ruff ejecutado sin violaciones de formato ni errores de sintaxis.", bold_prefix="DoD 2 (Linter Limpio): ")
    add_bullet(doc, "Imagen Docker construida y publicada exitosamente en ghcr.io/edw11n/db:latest.", bold_prefix="DoD 3 (Docker en GHCR): ")
    add_bullet(doc, "Despliegue automático completado y verificado en Vercel.", bold_prefix="DoD 4 (Vercel Deploy): ")
    add_bullet(doc, "Feature Flag verificado y configurado en ConfigCat conforme al porcentaje de rollout asignado.", bold_prefix="DoD 5 (Feature Flag Activo): ")

    # 8. Conclusiones y Próximos Pasos
    add_header_styled(doc, "8. Conclusiones y Plan de Acción Inmediato", level=1)
    add_styled_paragraph(doc,
        "La puesta en práctica de los Talleres 3 y 4 dota al proyecto de la calculadora de un marco metodológico "
        "y técnico robusto, garantizando alta velocidad de entrega con riesgo operacional mínimo:")
    add_bullet(doc, "Toda nueva historia de usuario deberá ser evaluada con los 4 criterios de TBD antes de ingresar a Sprint Planning.", bold_prefix="Acción 1: ")
    add_bullet(doc, "Ningún Pull Request podrá permanecer abierto más de 24 horas sin ser integrado o cerrado.", bold_prefix="Acción 2: ")
    add_bullet(doc, "Todo cambio visual en frontend o lógica de negocio nueva deberá nacer cubierto por un Feature Toggle de ConfigCat.", bold_prefix="Acción 3: ")

    output_path = r"c:\Users\Edwin\Documents\DIPLOMADO\MODULO 2\calculadora\Informe_Talleres_3_y_4_Miro.docx"
    doc.save(output_path)
    print(f"Report successfully saved to: {output_path}")

if __name__ == "__main__":
    generate_report()
