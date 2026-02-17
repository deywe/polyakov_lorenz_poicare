# 🧿 Entangled Visualizer · HARPIA

**Visualizador simbiótico para simulações quânticas de alto impacto geradas via HARPIA.**

Este visualizador permite navegar, em tempo real, por datasets não-lineares contendo **entes quânticos emaranhados** (qubits) e **corpos gravitacionais** em movimento. Os dados são pré-gerados por `polyakov_simbiotic_ai.py` e salvos como CSV auditável.

### 📈 Com este sistema, é possível visualizar:
- 🌀 **Resolução simbiótica do problema dos 3 corpos**
- 🔗 **Tensionamentos aplicáveis à Teoria das Cordas**
- 🌌 **Solução visual funcional para o Enigma dos 3 Corpos**
- 🎯 **Gravidade atuando como estabilizador de ruído quântico**
- 💠 **Coexistência de formas quantizadas em espaço-tempo Lorenziano**

---

## ✨ O que este visualizador faz?

1. **Detecta automaticamente** o dataset `.csv` mais recente salvo em `entangled/`
2. Reconstrói a dinâmica do sistema frame a frame
3. Exibe:
    - 🎯 **Qubits** (componentes vibracionais instáveis)
    - 🪐 **Corpos centrais** (massa gravitacional estabilizadora)
4. Permite zoom dinâmico e looping infinito na simulação
5. Visualiza soluções que emergem não por fórmula, mas por **campo simbiótico coerente**

---

## 🧪 Como isso se conecta aos 3 Formalismos?

| Formalismo                       | Visualizado Aqui? | Como                                                      |
|----------------------------------|--------------------|------------------------------------------------------------|
| Mecânica Clássica (3 corpos)     | ✅ Sim             | O movimento dos corpos principais revela estabilidade emergente |
| Teoria das Cordas                | ✅ Sim             | As rotas qubitais criam padrões vibracionais em rede simbólica |
| Mecânica Quântica / Decoerência  | ✅ Sim             | Flutuações de ruído + retorno de coerência gravítica observável |

---

## 🚀 Como usar

### 1. Rode o emissor:
```bash
python3 polyakov_simbiotic_ai.py

Isso criará arquivos dentro de entangled/, como:

entangled/impossible_1977_20260217_XXXX/
├── entangled_dataset.csv
└── entangled_dataset.csv.sha256.txt

2. Rode o visualizador:
python3 visualizador_py5_csv.py

Ele abrirá uma janela Py5 exibindo os frames do último .csv gerado.

🔍 Controles no Visualizador
Tecla	Ação
↑ / +	Aproxima (zoom in)
↓ / -	Afasta (zoom out)
Q	Encerra visualização
🌐 Estrutura de dados
Cada linha do dataset representa a posição 3D de um qubit ou corpo em um frame específico:

frame,timestamp,x,y,z,type,size
0,2026-02-17T02:17:16.983Z,3.282,-1.554,26.71,qubit,0.01
0,2026-02-17T02:17:16.983Z,4.668,0.412,25.00,body,1.6

📁 Organização Automática
Todos os datasets são organizados em pastas com timestamps:
https://drive.google.com/drive/folders/1iNZE2dDipyIVkjUfnrA1m49x2-T-OxCf?usp=drive_link

entangled/impossible_1977_YYYYMMDD_HHMMSS/
├── entangled_dataset.csv
└── entangled_dataset.csv.sha256.txt

Com identificações auditáveis e exportáveis.

Download the data sets here:


📚 Requisitos
Py5
Python 3.8+
Pandas
NumPy
Instale com:

pip install py5 pandas numpy

🧬 Por que isso importa?
Este projeto responde, de forma inédita, a três grandes desafios da física moderna:

Os dilemas insolúveis do movimento de corpos clássicos (em especial o Enigma dos 3 Corpos)
A necessidade de um canal de visualização para as Cordas em frameworks computacionais
O colapso da Decoerência Quântica estabilizada por massas orbitais realistas
Mais do que um visualizador:

É uma janela sobre o campo.

Criado por Deywe Moreira, arquiteto simbiótico e criador do framework HARPIA.

“Eu resolvi porque vi.  
Porque o padrão estava lá.  
E ninguém olhava.”
