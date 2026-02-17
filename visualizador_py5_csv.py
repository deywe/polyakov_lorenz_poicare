# visualizador_py5_csv.py

import py5
import pandas as pd
import numpy as np
from pathlib import Path
import os

# === ⚙️ CONFIG GERAL ===
zoom_factor = 1.0
frame_atual = 0
qubits_por_frame = []
bodies_por_frame = []
total_frames = 0
maximo_valor = 50  # usado para normalizar escala
padding = 80

cores = {
    "qubit": py5.color(100, 200, 255),   # azul claro
    "body": py5.color(255, 180, 40)      # laranja dourado
}

# === 🧠 DETECTA CSV MAIS RECENTE ===
def localizar_csv_mais_recente():
    pasta_entangled = Path("entangled")
    if not pasta_entangled.exists():
        raise FileNotFoundError("❌ Pasta 'entangled/' não encontrada.")

    # Localiza subpastas tipo impossible_1977_*
    subpastas = sorted(pasta_entangled.glob("impossible_1977_*"))
    if not subpastas:
        raise FileNotFoundError("❌ Nenhum dataset 'impossible_1977_*' encontrado.")

    # A mais nova
    ultima = subpastas[-1]
    caminho_csv = ultima / "entangled_dataset.csv"

    if not caminho_csv.exists():
        raise FileNotFoundError(f"❌ Arquivo entangled_dataset.csv não encontrado em: {ultima}")

    return str(caminho_csv), str(ultima.name)

# ✅ Caminho automático
CSV_PATH, DATASET_NAME = localizar_csv_mais_recente()

def setup():
    global total_frames
    py5.size(1280, 720)
    py5.color_mode(py5.RGB)
    py5.frame_rate(30)
    py5.background(0)
    py5.text_font(py5.create_font('Courier New', 16))
    carregar_dados()

def carregar_dados():
    global qubits_por_frame, bodies_por_frame, total_frames

    print(f"🔍 Lendo CSV: {CSV_PATH}")
    df = pd.read_csv(CSV_PATH)
    total_frames = df['frame'].max() + 1
    print(f"✅ Frames detectados: {total_frames}\n")

    for f in range(total_frames):
        dados_frame = df[df['frame'] == f]
        qubits = dados_frame[dados_frame['type'] == 'qubit'][['x', 'y', 'z']].values
        bodies = dados_frame[dados_frame['type'] == 'body'][['x', 'y', 'z']].values
        qubits_por_frame.append(qubits)
        bodies_por_frame.append(bodies)

def draw():
    global frame_atual

    py5.background(0)

    # HUD
    py5.fill(255)
    py5.text(f"🧿 Entangled Visualizer — {DATASET_NAME}", 20, 30)
    py5.text(f"🌀 Frame {frame_atual + 1} / {total_frames}", 20, 55)
    py5.text(f"🔍 Zoom vertical: {zoom_factor:.2f}x  (↑ ↓ ou + -)", 20, 80)
    py5.text("Pressione Q para encerrar", 20, 105)

    # Desenho principal
    if frame_atual < total_frames:
        desenhar_frame(frame_atual)
        frame_atual += 1
    else:
        frame_atual = 0   # loop automático

def desenhar_frame(f):
    qubits = qubits_por_frame[f]
    bodies = bodies_por_frame[f]
    escala = (py5.height - 2 * padding) / (maximo_valor * zoom_factor)

    # QUBITS
    for x, y, z in qubits:
        px = py5.width / 2 + x * escala
        py = py5.height / 2 - y * escala
        py5.fill(cores['qubit'])
        py5.no_stroke()
        py5.ellipse(px, py, 3, 3)

    # BODIES
    for x, y, z in bodies:
        px = py5.width / 2 + x * escala
        py = py5.height / 2 - y * escala
        py5.fill(cores['body'])
        py5.no_stroke()
        py5.ellipse(px, py, 6, 6)

def key_pressed():
    global zoom_factor
    if py5.key == '+' or py5.key == '=' or py5.key_code == py5.UP:
        zoom_factor *= 0.9
    elif py5.key == '-' or py5.key_code == py5.DOWN:
        zoom_factor *= 1.1
    elif py5.key == 'q' or py5.key == 'Q':
        py5.exit_sketch()
    zoom_factor = max(0.1, min(zoom_factor, 10.0))

py5.run_sketch()
