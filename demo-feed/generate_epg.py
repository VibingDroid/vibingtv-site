#!/usr/bin/env python3
"""Genera demo_epg.xml con programación XMLTV válida alrededor de la fecha actual (-1d a +3d)
para pruebas de revisión de Google Play Console (App Access) sin contenido con copyright."""

from datetime import datetime, timedelta, timezone
from pathlib import Path

CHANNELS = [
    ("open.bbb", "Big Buck Bunny (CC)", "Animación", [
        ("Big Buck Bunny — Cortometraje", "Cortometraje Open Movie de Blender Foundation (CC BY 3.0)."),
        ("Making of Big Buck Bunny", "Recorrido técnico por la producción abierta 3D."),
        ("Maratón Open Animation", "Selección de cortos libres Creative Commons."),
    ]),
    ("open.sintel", "Sintel (CC)", "Fantasía", [
        ("Sintel — Open Movie", "Historia de fantasía creada por Blender Institute (CC BY 3.0)."),
        ("Diseño de personajes y arte", "Documental abierto sobre el pipeline de Blender."),
        ("Sintel — Edición Director", "Proyección en alta definición libre de derechos."),
    ]),
    ("open.tos", "Tears of Steel (CC)", "Ciencia Ficción", [
        ("Tears of Steel — VFX Open Movie", "Cortometraje de ciencia ficción y efectos visuales abiertos (CC BY 3.0)."),
        ("Composición y VFX en Blender", "Sesión técnica sobre tracking y renderizado libre."),
    ]),
    ("open.elephants", "Elephants Dream (CC)", "Animación", [
        ("Elephants Dream", "Primera película abierta producida con software libre (CC BY 2.5)."),
        ("Archivo Open Movies", "Retrospectiva de animación Creative Commons."),
    ]),
    ("open.hls.mux", "Test Stream HLS 1080p", "Tecnología", [
        ("Señal de prueba HLS adaptativa", "Stream de referencia multi-bitrate (360p a 1080p) para verificación de reproductor."),
        ("Diagnóstico de buffer y códecs", "Emisión continua de prueba técnica HLS."),
    ]),
    ("open.hls.apple", "Apple BipBop HLS", "Tecnología", [
        ("Stream de referencia fMP4", "Flujo HLS con múltiples pistas de audio y subtítulos para test de reproducción."),
        ("Verificación de pistas y sincronía", "Señal de prueba estándar HLS."),
    ]),
]


def fmt_xmltv(dt: datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S +0000")


def main() -> None:
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start_window = now - timedelta(hours=24)
    end_window = now + timedelta(hours=72)

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<tv generator-info-name="VibingTV Demo EPG Generator">',
    ]
    for ch_id, ch_name, _, _ in CHANNELS:
        lines.append(f'  <channel id="{ch_id}">')
        lines.append(f'    <display-name>{ch_name}</display-name>')
        lines.append('  </channel>')

    for ch_id, _, category, slots in CHANNELS:
        cursor = start_window
        idx = 0
        while cursor < end_window:
            nxt = cursor + timedelta(hours=2)
            title, desc = slots[idx % len(slots)]
            lines.append(
                f'  <programme start="{fmt_xmltv(cursor)}" stop="{fmt_xmltv(nxt)}" channel="{ch_id}">'
            )
            lines.append(f'    <title lang="es">{title}</title>')
            lines.append(f'    <desc lang="es">{desc}</desc>')
            lines.append(f'    <category lang="es">{category}</category>')
            lines.append('  </programme>')
            cursor = nxt
            idx += 1

    lines.append('</tv>')
    out_path = Path(__file__).with_name("demo_epg.xml")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {out_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
