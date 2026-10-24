import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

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
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(30, 58, 138) # Navy #1E3A8A
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
    elif level == 2:
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(37, 99, 235) # Blue #2563EB
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
    elif level == 3:
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42) # Slate #0F172A
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(2)
    return h

def add_styled_paragraph(doc, text="", bold_prefix=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Calibri'
        r_bold.font.size = Pt(10.5)
        r_bold.font.bold = True
        r_bold.font.color.rgb = RGBColor(30, 41, 59)
    if text:
        r_text = p.add_run(text)
        r_text.font.name = 'Calibri'
        r_text.font.size = Pt(10.5)
        r_text.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Calibri'
        r_bold.font.size = Pt(10)
        r_bold.font.bold = True
        r_bold.font.color.rgb = RGBColor(30, 41, 59)
    r_text = p.add_run(text)
    r_text.font.name = 'Calibri'
    r_text.font.size = Pt(10)
    r_text.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_callout(doc, text, bold_title="NOTA:"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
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
    r_t.font.size = Pt(10)
    r_t.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def format_table(tbl, col_widths, headers, rows_data):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_row = tbl.rows[0]
    for i, h_text in enumerate(headers):
        cell = hdr_row.cells[i]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(h_text)
        run.font.name = 'Calibri'
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
    
    for r_idx, row_values in enumerate(rows_data):
        row = tbl.add_row()
        fill_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_values):
            cell = row.cells[c_idx]
            set_cell_background(cell, fill_color)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(val)
            run.font.name = 'Calibri'
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(30, 41, 59)
            if c_idx == 0:
                run.font.bold = True
                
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

def build_taller_6_report(output_filename="Informe_Taller_6_Continuous_Deployment.docx"):
    doc = Document()
    
    # Page setup (Letter, 1 inch margins)
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        section.different_first_page_header_footer = False

    # Title & Subtitle
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    t_run = title_p.add_run("TALLER 6: SPRINT REVIEW, RETROSPECTIVE Y LIBERACIÓN SEGURA EN CONTINUOUS DEPLOYMENT")
    t_run.font.name = 'Calibri'
    t_run.font.size = Pt(18)
    t_run.font.bold = True
    t_run.font.color.rgb = RGBColor(30, 58, 138)

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_after = Pt(12)
    s_run = sub_p.add_run("Módulo 2: DevOps, Trunk-Based Development y Continuous Delivery • Caso: Pagos Express")
    s_run.font.name = 'Calibri'
    s_run.font.size = Pt(11)
    s_run.font.italic = True
    s_run.font.color.rgb = RGBColor(71, 85, 105)

    add_callout(
        doc,
        "Este informe documenta la ejecución del Taller 6, abordando la evolución de las ceremonias de Scrum hacia un entorno de Despliegue Continuo (CD) y Trunk-Based Development (TBD). Se incluye la resolución práctica de la crisis de 'Pagos Express', la instrumentación de métricas de observabilidad, la estrategia de liberación en anillos (Canary Release) mediante ConfigCat, y la versión 3.0 del Scrum + TBD Playbook.",
        "PROPÓSITO Y ALCANCE:"
    )

    # 1. Metadatos
    add_header_styled(doc, "1. Ficha Técnica y Prerrequisitos del Taller", level=1)
    meta_headers = ["Elemento", "Detalle de Implementación"]
    meta_rows = [
        ["Formato", "Hands-on + Simulación real + Decisiones de equipo colegiadas"],
        ["Nivel", "Profesional / Nivel Diplomado Avanzado"],
        ["Infraestructura Base", "Repo GitHub + Render (Docker desde GHCR) + ConfigCat (Feature Flags)"],
        ["Tablero Interactivo Miro", "https://miro.com/app/board/uXjVEVgJjj8= (5 Frames creados vía MCP)"],
        ["Prerrequisitos Validados", "Talleres 1 a 4 completados; Pipeline CI/CD automático; DoD técnico en producción."],
        ["Objetivo General", "Adaptar Review y Retro a cadencia CD; institucionalizar la liberación segura de valor."]
    ]
    meta_tbl = doc.add_table(rows=1, cols=2)
    format_table(meta_tbl, [2.2, 4.5], meta_headers, meta_rows)

    # 2. Caso de Estudio
    add_header_styled(doc, "2. Caso de Estudio: 'La funcionalidad de Pagos Express ya está en main, pero nadie se atreve a activarla'", level=1)
    add_styled_paragraph(doc, "El equipo lleva 2 sprints operando con auto-deploy a Render, ConfigCat y DoD técnico. La funcionalidad transaccional 'Pagos Express en 1-Clic' fue integrada a main hace 9 días bajo el toggle 'pagos-express-v1' (en OFF para el 100% de usuarios). Aunque cumple el DoD técnico y pasó CI, el equipo enfrenta 7 hechos críticos que paralizan la liberación:", bold_prefix="Contexto de Crisis: ")

    facts = [
        ("Hecho 1 (Presión Comercial): ", "El PO exige activar el toggle al 20% este viernes debido a que Marketing lanzó la campaña anticipadamente."),
        ("Hecho 2 (Inestabilidad en Producción): ", "El último deploy automático hace 2 días falló el health check durante 11 minutos; se resolvió con rollback manual."),
        ("Hecho 3 (Deuda Técnica de Flags): ", "Existen 3 Feature Toggles antiguos con más de 45 días activos sin limpiar en código."),
        ("Hecho 4 (Caída de Integración): ", "Solo se realizaron 4 integraciones a main en el sprint actual (violación del estándar TBD diario)."),
        ("Hecho 5 (Pruebas Flaky): ", "Un desarrollador mantuvo una rama viva 4 días porque el CI fallaba intermitentemente por un test flaky."),
        ("Hecho 6 (Ceguera de Observabilidad): ", "No existe ninguna métrica instrumentada de tasa de error de pasarela ni conversión al encender el flag."),
        ("Hecho 7 (Desalineación con Negocio): ", "El stakeholder ya anunció internamente que 'Pagos Express ya está listo y entregado'.")
    ]
    for pfx, txt in facts:
        add_bullet(doc, txt, bold_prefix=pfx)

    # 3. Adaptación del Sprint Review
    add_header_styled(doc, "3. Adaptación del Sprint Review al Continuous Deployment", level=1)
    add_styled_paragraph(doc, "En Continuous Deployment, la regla de oro es disociar el Despliegue (técnico y continuo) de la Liberación (comercial y controlada). La siguiente tabla resume la transformación radical de la ceremonia:", bold_prefix="Principio de Disociación: ")

    review_headers = ["Dimensión", "Sprint Review Clásico", "Sprint Review en CD + TBD"]
    review_rows = [
        ["Objeto de la Demo", "Incremento acumulado al final del sprint.", "Lo que ya está desplegado en producción o detrás de flag."],
        ["Naturaleza de Entrega", "Todo o nada (Big Bang release).", "Valor incremental y liberable por cohortes de usuarios."],
        ["Entorno de Ejecución", "Ambiente Staging o local de desarrollo.", "Producción real (Render) conmutando toggles en ConfigCat."],
        ["Feedback", "Teórico / Tardío al final del ciclo.", "Continuo, basado en métricas y telemetría de usuario real."],
        ["Enfoque Central", "¿Qué construimos durante el sprint?", "¿Qué valor recibieron los usuarios y qué liberamos hoy?"]
    ]
    review_tbl = doc.add_table(rows=1, cols=3)
    format_table(review_tbl, [1.8, 2.4, 2.5], review_headers, review_rows)

    add_header_styled(doc, "3.1 Guion de Simulación: Demo de Pagos Express", level=2)
    add_bullet(doc, "Reducción de fricción en el checkout móvil (de 5 pasos a 1 clic).", bold_prefix="1. Problema de usuario: ")
    add_bullet(doc, "Desplegado en main (Render) hace 9 días; toggle 'pagos-express-v1' en OFF global.", bold_prefix="2. Estado de liberación: ")
    add_bullet(doc, "El Developer proyecta Render con toggle OFF (checkout clásico). Conmuta en ConfigCat para usuarios '@empresa.com' y demuestra la compra instantánea en 1.2 segundos sin afectar a usuarios externos.", bold_prefix="3. Demo Técnica en Vivo: ")
    add_bullet(doc, "Se transparenta ante el PO que la funcionalidad es viable, pero se carece de métricas de telemetría para habilitarla a clientes externos sin riesgo.", bold_prefix="4. Evidencia y Riesgo: ")
    add_bullet(doc, "El PO y el Developer presentan a Negocio el plan de encendido progresivo (Canary) supeditado a la observabilidad.", bold_prefix="5. Acuerdo con Stakeholders: ")

    # 4. Adaptación de la Sprint Retrospective
    add_header_styled(doc, "4. Adaptación de la Sprint Retrospective a CD + TBD", level=1)
    add_styled_paragraph(doc, "La Retrospectiva deja de enfocarse en puntos de historia para auditar la Salud del Pipeline, la Disciplina TBD y el Flujo de Valor. A continuación se presenta el resultado de la sesión de trabajo en el tablero colaborativo (Miro):", bold_prefix="Auditoría de Flujo: ")

    retro_headers = ["Categoría Miro", "Hallazgos y Post-its del Equipo"]
    retro_rows = [
        ["🟢 Lo que funcionó bien", "• Auto-deploy automático a Render funcionando tras cada commit en main.\n• El feature toggle protegió producción: cero incidentes en clientes finales.\n• DoD técnico riguroso cumplido en las 4 integraciones logradas."],
        ["🟡 Lo que generó fricción", "• Marketing lanzó campaña antes de tiempo por malentendido 'deploy vs release'.\n• Faltó observabilidad en los Criterios de Aceptación (ACs) de la historia.\n• 3 toggles antiguos (>45 días) siguen en el código generando ruido y deuda."],
        ["🔴 Rompió flujo / Miedo", "• Test flaky en el CI forzó una rama de 4 días y redujo integraciones a 4.\n• Health check fallido por 11 min sin auto-rollback inmediato (miedo al CD).\n• Presión por activar el toggle al 20% a ciegas este viernes."],
        ["🚀 Acciones de Mejora", "1. Aislar inmediatamente el test flaky a suite de cuarentena (Owner: Dev Lead, 24h).\n2. Instrumentar métricas de observabilidad de pagos antes del viernes (Owner: Dev+DevOps).\n3. Política de ciclo de vida de toggles (TTL ≤ 30 días) y limpieza de los 3 zombies."]
    ]
    retro_tbl = doc.add_table(rows=1, cols=2)
    format_table(retro_tbl, [2.2, 4.5], retro_headers, retro_rows)

    # 5. Liberación Segura de Valor
    add_header_styled(doc, "5. Protocolo de Liberación Segura de Valor (Caso Pagos Express)", level=1)
    add_styled_paragraph(doc, "El equipo resolvió la tensión entre la exigencia comercial del PO y la estabilidad del sistema mediante una Liberación Progresiva en Anillos (Canary Rollout) respaldada por Guardrails y Kill-Switch instantáneo:", bold_prefix="Estrategia de Release: ")

    ring_headers = ["Fase / Anillo", "Audiencia Objetivo", "Fecha y Hora", "Condición de Avance"]
    ring_rows = [
        ["Ring 0 (Interno)", "100% Empleados (@empresa.com)", "Jueves 14:00", "0 errores en 50 transacciones simuladas."],
        ["Ring 1 (Canary 1-5%)", "1% a 5% Usuarios reales aleatorios", "Viernes 09:00", "Monitoreo de 4 horas; tasa de éxito ≥ 98.5%."],
        ["Ring 2 (Target 20%)", "20% Usuarios reales", "Viernes 14:00", "Cumple meta comercial con dashboard en verde."],
        ["Ring 3 (General 100%)", "100% Todos los usuarios", "Lunes 10:00", "72 horas de estabilidad sin degradación de latencia."]
    ]
    ring_tbl = doc.add_table(rows=1, cols=4)
    format_table(ring_tbl, [1.5, 2.0, 1.4, 1.8], ring_headers, ring_rows)

    add_header_styled(doc, "5.1 Guardrails de Observabilidad y Criterio de Kill-Switch", level=2)
    add_bullet(doc, "Tasa de Éxito de Transacción ≥ 98.5% | Errores HTTP 5xx ≤ 0.5% | Latencia p95 ≤ 450 ms.", bold_prefix="SLOs y Guardrails: ")
    add_bullet(doc, "Si la tasa de error 5xx supera el 1% o la pasarela falla >2% durante 3 minutos continuos, se commuta el toggle 'pagos-express-v1' a OFF en ConfigCat inmediatamente.", bold_prefix="Kill-Switch en ConfigCat: ")
    add_bullet(doc, "El apagado por toggle toma menos de 30 segundos y no requiere nuevo despliegue ni reinicio de contenedores.", bold_prefix="Tiempo de Recuperación (MTTR): ")

    # 6. Actualización del Playbook
    add_header_styled(doc, "6. Actualización Oficial del Scrum + TBD Playbook (Versión 3.0)", level=1)
    add_styled_paragraph(doc, "Se incorporan al Playbook de la organización las siguientes políticas oficiales:", bold_prefix="Nuevas Reglas de Operación: ")

    add_bullet(doc, "Todo ítem de demo se muestra directamente en producción; se prohíben demos en entornos locales desconectados.", bold_prefix="1. Estándar de Sprint Review: ")
    add_bullet(doc, "La Retro audita obligatoriamente métricas DORA: Lead Time, frecuencia de despliegue, tasa de fallos de CI y vida de ramas.", bold_prefix="2. Estándar de Sprint Retrospective: ")
    add_bullet(doc, "Todo Feature Toggle debe tener dueño, fecha de creación y TTL máximo de 30 días. Al llegar al 100% de rollout, se agenda automáticamente un ticket de deuda técnica para eliminar el if/else.", bold_prefix="3. Política de Feature Toggles: ")
    add_bullet(doc, "Ningún desarrollador tolerará un test flaky: prueba inestable se aísla de inmediato a suite separada para no bloquear main.", bold_prefix="4. Tolerancia Cero a Flaky Tests: ")

    add_callout(
        doc,
        "Checklist de Fase 1 completado al 100%: Pipeline CI/CD automatizado, Render en CD, ConfigCat operativo, DoR/DoD calibrados y ceremonias de Review y Retro adaptadas con éxito al flujo continuo.",
        "CIERRE DE FASE 1:"
    )

    doc.save(output_filename)
    print(f"Reporte exitosamente generado en: {output_filename}")

if __name__ == "__main__":
    build_taller_6_report("c:\\Users\\Edwin\\Documents\\DIPLOMADO\\MODULO 2\\calculadora\\Informe_Taller_6_Continuous_Deployment.docx")
    build_taller_6_report("c:\\Users\\Edwin\\Documents\\DIPLOMADO\\MODULO 2\\calculadora\\Taller 6.docx")
