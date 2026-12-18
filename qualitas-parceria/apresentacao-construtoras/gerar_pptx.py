"""Gera a apresentação comercial da Qualitas para construtoras (identidade preta e dourada)."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "Qualitas-Apresentacao-Construtoras.pptx")

BG = RGBColor(0x21, 0x25, 0x28)
PANEL = RGBColor(0x2B, 0x30, 0x34)
GOLD = RGBColor(0xC9, 0xA4, 0x5C)
GOLD_LIGHT = RGBColor(0xE6, 0xCF, 0x9A)
TEXT = RGBColor(0xF2, 0xEF, 0xE8)
MUTED = RGBColor(0xA9, 0xA3, 0x9A)
TITLE_FONT = "Cambria"
BODY_FONT = "Arial"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def new_slide():
    s = prs.slides.add_slide(BLANK)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = BG
    return s


def rect(s, x, y, w, h, color, line=None):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid()
    r.fill.fore_color.rgb = color
    if line:
        r.line.color.rgb = line
        r.line.width = Pt(1.25)
    else:
        r.line.fill.background()
    r.shadow.inherit = False
    return r


def text(s, x, y, w, h, runs, size=18, color=TEXT, font=BODY_FONT, bold=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.15, space_after=6):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, overrides)."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        p.space_after = Pt(space_after)
        parts = para if isinstance(para, list) else [(para, {})]
        for t, o in parts:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", False)
            f.color.rgb = o.get("color", color)
    return tb


def gold_line(s, x, y, w):
    rect(s, x, y, w, 0.04, GOLD)


def header(s, kicker, title, n):
    s.shapes.add_picture(os.path.join(ASSETS, "logo-dourado.png"), Inches(11.25), Inches(0.35), height=Inches(0.62))
    text(s, 0.7, 0.45, 9.5, 0.35, kicker.upper(), size=12, color=GOLD, bold=True)
    text(s, 0.7, 0.8, 10.3, 0.9, title, size=34, font=TITLE_FONT, bold=True, color=TEXT)
    gold_line(s, 0.7, 1.72, 1.2)
    text(s, 12.2, 7.0, 0.8, 0.3, f"{n:02d}", size=11, color=MUTED, align=PP_ALIGN.RIGHT)
    text(s, 0.7, 7.0, 8, 0.3, "Qualitas Engenharia  ·  Avaliação Técnica Pré-Entrega", size=10, color=MUTED)


def card(s, x, y, w, h, title, body, num=None, title_size=17, body_size=13):
    rect(s, x, y, w, h, PANEL)
    rect(s, x, y, 0.06, h, GOLD)
    ty = y + 0.25
    if num is not None:
        text(s, x + 0.3, ty, w - 0.5, 0.45, num, size=22, font=TITLE_FONT, bold=True, color=GOLD)
        ty += 0.5
    text(s, x + 0.3, ty, w - 0.5, 0.6, title, size=title_size, bold=True, color=GOLD_LIGHT)
    text(s, x + 0.3, ty + 0.55, w - 0.5, h - (ty - y) - 0.7, body, size=body_size, color=TEXT)


# 1. Capa
s = new_slide()
s.shapes.add_picture(os.path.join(ASSETS, "imagem-generica-obra.jpg"), Inches(7.4), Inches(0), height=Inches(7.5))
shade = rect(s, 7.4, 0, 5.95, 7.5, BG)
shade.fill.transparency = 0  # placeholder; overlay transparency set below via XML
from pptx.oxml.ns import qn
sf = shade.fill._xPr.find(qn("a:solidFill"))
clr = sf[0]
alpha = clr.makeelement(qn("a:alpha"), {"val": "45000"})
clr.append(alpha)
rect(s, 7.4, 0, 0.06, 7.5, GOLD)
s.shapes.add_picture(os.path.join(ASSETS, "logo-dourado.png"), Inches(0.7), Inches(0.7), height=Inches(1.1))
text(s, 0.7, 2.35, 6.4, 0.4, "PARA CONSTRUTORAS E INCORPORADORAS", size=13, color=GOLD, bold=True)
text(s, 0.7, 2.8, 6.4, 2.2, "Avaliação Técnica Pré-Entrega das Áreas Comuns", size=40, font=TITLE_FONT, bold=True, spacing=1.0)
gold_line(s, 0.7, 5.0, 1.4)
text(s, 0.7, 5.25, 6.3, 1.0, "Uma verificação independente das áreas comuns antes da assembleia de instalação do condomínio.", size=17, color=MUTED)
text(s, 0.7, 6.85, 6.3, 0.35, "Goiânia  ·  qualitasengenharia.com.br", size=11, color=MUTED)

# 2. O momento
s = new_slide()
header(s, "O momento", "A entrega tem data marcada.", 2)
text(s, 0.7, 2.1, 6.2, 2.2, [
    "Na assembleia de instalação, a construtora entrega ao primeiro síndico as áreas comuns, os documentos e o manual.",
    "O síndico chega com a lista dele.",
], size=19, spacing=1.25, space_after=14)
for i, t in enumerate([
    "Pendências descobertas pela lista do síndico",
    "Correções feitas com o prédio já ocupado",
    "Conversa sem um registro independente do estado entregue",
]):
    y = 4.35 + i * 0.72
    rect(s, 0.7, y + 0.12, 0.14, 0.14, GOLD)
    text(s, 1.05, y, 5.8, 0.6, t, size=16, color=TEXT)
rect(s, 7.6, 2.1, 5.0, 4.3, PANEL, line=GOLD)
text(s, 8.0, 2.6, 4.2, 0.4, "A PERGUNTA", size=12, color=GOLD, bold=True)
text(s, 8.0, 3.1, 4.2, 2.4, "Na próxima assembleia, vocês chegam com o quê?", size=32, font=TITLE_FONT, bold=True, color=GOLD_LIGHT, spacing=1.05)

# 3. O que é
s = new_slide()
header(s, "O serviço", "O que é a Avaliação Pré-Entrega", 3)
text(s, 0.7, 2.05, 11.9, 1.2, [[("Uma engenheira de fora verifica as áreas comuns antes da entrega, aponta o que precisa de ajuste ", {}),
     ("a tempo de corrigir", {"color": GOLD_LIGHT, "bold": True}),
     (" e registra o estado entregue em documento com ART.", {})]], size=21, spacing=1.2)
cards = [
    ("Independente", "Contratada pela construtora, com honorários definidos antes da vistoria e todos os achados registrados no documento."),
    ("Antes da entrega", "Os achados chegam com tempo para a sua equipe planejar e executar as correções antes da assembleia."),
    ("Responsabilidade técnica", "Vistoria de entrega e recebimento de obra, conforme a ABNT NBR 13752, com ART emitida pela responsável técnica."),
]
for i, (t, b) in enumerate(cards):
    card(s, 0.7 + i * 4.05, 3.65, 3.8, 2.95, t, b)

# 4. Como funciona
s = new_slide()
header(s, "Como funciona", "Seis etapas, a partir da data da assembleia", 4)
steps = [
    ("Alinhamento", "Data da assembleia, áreas, sistemas e quem acompanha."),
    ("Documentos e plano", "Projetos, memorial, material de venda e relatórios das instaladoras."),
    ("Vistoria inicial", "Campo, com acompanhamento da equipe da obra."),
    ("Relatório de pendências", "Achados priorizados por criticidade, com foto e local."),
    ("Correções e reinspeção", "Sua equipe corrige; verificamos o que foi informado."),
    ("Documento final", "Documento com ART e reunião de resultados."),
]
w = 1.92
for i, (t, b) in enumerate(steps):
    x = 0.7 + i * (w + 0.1)
    rect(s, x, 2.25, w, 3.6, PANEL)
    rect(s, x, 2.25, w, 0.06, GOLD)
    text(s, x + 0.2, 2.5, w - 0.3, 0.6, f"{i + 1:02d}", size=30, font=TITLE_FONT, bold=True, color=GOLD)
    text(s, x + 0.2, 3.25, w - 0.35, 0.8, t, size=15, bold=True, color=GOLD_LIGHT, spacing=1.05)
    text(s, x + 0.2, 4.15, w - 0.35, 1.6, b, size=12.5, color=TEXT)
text(s, 0.7, 6.15, 11.9, 0.6, "O cronograma é montado de trás para frente a partir da assembleia, com comunicação imediata dos achados relevantes.", size=14, color=MUTED)

# 5. O que é verificado
s = new_slide()
header(s, "Escopo", "O que é verificado", 5)
left = [
    "Fachada e cobertura, com apoio de drone",
    "Impermeabilização e áreas molhadas",
    "Caimentos, inclinações, acessos e rampas",
    "Guarda-corpos, corrimãos e esquadrias",
    "Áreas de lazer e equipamentos previstos",
    "Conformidade com memorial e material de venda",
]
right = [
    "Instalações elétricas, com engenheiro eletricista",
    "Bombas e sistemas mecânicos, com engenheiro mecânico",
    "Acompanhamento de testes das instaladoras (hidrantes, estanqueidade, bombas)",
    "Videoinspeção de tubulações, quando contratada",
]
rect(s, 0.7, 2.1, 5.85, 4.55, PANEL)
text(s, 1.0, 2.35, 5.3, 0.4, "VERIFICAÇÃO TÉCNICA", size=12, color=GOLD, bold=True)
for i, t in enumerate(left):
    y = 2.9 + i * 0.6
    rect(s, 1.0, y + 0.1, 0.12, 0.12, GOLD)
    text(s, 1.3, y, 5.1, 0.55, t, size=15)
rect(s, 6.8, 2.1, 5.85, 4.55, PANEL)
text(s, 7.1, 2.35, 5.3, 0.4, "COM ESPECIALISTAS", size=12, color=GOLD, bold=True)
for i, t in enumerate(right):
    y = 2.9 + i * 0.85
    rect(s, 7.1, y + 0.1, 0.12, 0.12, GOLD)
    text(s, 7.4, y, 5.0, 0.8, t, size=15)
text(s, 0.7, 6.75, 11.9, 0.3, "O escopo final e a amostragem são definidos em cada proposta.", size=12, color=MUTED)

# 6. Entregáveis
s = new_slide()
header(s, "Entregáveis", "O que a construtora recebe", 6)
deliv = [
    ("Plano de inspeção", "Áreas, sistemas, documentos analisados e cronograma até a assembleia."),
    ("Relatório de pendências", "Cada achado com local, foto, critério e prioridade, para planejar as correções."),
    ("Documento final com ART", "Metodologia, limites e a situação de cada achado após a reinspeção."),
    ("Resumos", "Uma página para a diretoria e um resumo em linguagem simples para o síndico."),
]
for i, (t, b) in enumerate(deliv):
    x = 0.7 + (i % 2) * 6.05
    y = 2.1 + (i // 2) * 2.35
    card(s, x, y, 5.8, 2.1, t, b, title_size=18, body_size=14)

# 7. Transparência
s = new_slide()
header(s, "Transparência", "Cada pendência fica registrada", 7)
sit = [
    ("Corrigida e verificada", "Conferida na reinspeção."),
    ("Pendente", "Registrada com local e prioridade."),
    ("Em divergência", "A posição da construtora é registrada junto ao achado."),
    ("Não verificada", "Com o motivo: acesso, sistema desligado ou fora do escopo."),
]
for i, (t, b) in enumerate(sit):
    y = 2.1 + i * 1.08
    rect(s, 0.7, y, 6.2, 0.95, PANEL)
    rect(s, 0.7, y, 0.06, 0.95, GOLD)
    text(s, 1.0, y + 0.14, 5.7, 0.4, t, size=16, bold=True, color=GOLD_LIGHT)
    text(s, 1.0, y + 0.52, 5.7, 0.4, b, size=13)
rect(s, 7.3, 2.1, 5.35, 4.2, PANEL, line=GOLD)
text(s, 7.65, 2.4, 4.7, 0.4, "O QUE O DOCUMENTO NÃO É", size=12, color=GOLD, bold=True)
text(s, 7.65, 2.9, 4.7, 3.3, [
    "Não substitui habite-se, certificado do Corpo de Bombeiros nem o termo de recebimento.",
    "Não elimina a responsabilidade legal da construtora.",
    "Registra o que é aparente e acessível na data da vistoria, dentro do escopo contratado.",
], size=14.5, space_after=12)
text(s, 0.7, 6.55, 11.9, 0.4, "O serviço termina com o documento final, com ou sem pendências.", size=14, color=MUTED)

# 8. Quem faz
s = new_slide()
header(s, "Quem faz", "Responsável técnica e equipe", 8)
s.shapes.add_picture(os.path.join(ASSETS, "caritas-foto.png"), Inches(0.7), Inches(2.05), height=Inches(4.6))
rect(s, 0.7, 6.65, 5.1, 0.05, GOLD)
text(s, 6.2, 2.05, 6.4, 0.5, "Eng. Civil Cáritas Icassatti dos Anjos", size=22, font=TITLE_FONT, bold=True, color=GOLD_LIGHT)
text(s, 6.2, 2.6, 6.4, 0.35, "CREA-GO 13380/D  ·  IBAPE-GO 212", size=13, color=GOLD, bold=True)
items = [
    "Perita judicial com mais de 100 nomeações em Goiás",
    "12 anos em sistemas da qualidade (MRV e Brookfield)",
    "Pós-graduação em Engenharia Diagnóstica, Patologia e Perícias",
    "Auditora líder da qualidade",
]
for i, t in enumerate(items):
    y = 3.15 + i * 0.5
    rect(s, 6.2, y + 0.1, 0.11, 0.11, GOLD)
    text(s, 6.5, y, 6.1, 0.5, t, size=14)
rect(s, 6.2, 5.35, 6.45, 1.3, PANEL)
text(s, 6.45, 5.5, 6.0, 0.35, "EQUIPE", size=11, color=GOLD, bold=True)
text(s, 6.45, 5.85, 6.0, 0.8, "Eng. Ana Rodrigues Ramos  ·  Eng. Fabiana Barbosa  ·  engenheiros eletricista e mecânico parceiros", size=13)

# 9. Experiência
s = new_slide()
header(s, "Experiência", "Achados registrados antes da entrega", 9)
s.shapes.add_picture(os.path.join(ASSETS, "imagem-generica-obra.jpg"), Inches(0.7), Inches(2.05), width=Inches(5.3), height=Inches(3.5))
text(s, 0.7, 5.65, 5.3, 0.6, "Imagem ilustrativa. Cliente e fotos do caso mediante autorização.", size=11, color=MUTED)
text(s, 6.4, 2.05, 6.2, 0.6, "Vistoria de recebimento em empreendimento residencial de alto padrão em Goiânia. Exemplos de não conformidades registradas:", size=15, spacing=1.2)
finds = [
    "Tubulações sem guia e fiação desorganizada em quadros",
    "Espelhos e teclas com fixação inadequada",
    "Sifões e engates com instalação a verificar",
    "Resíduos de obra em ralos e sifões",
    "Requadração de esquadria sem vedação",
    "Rejunte de rodapé em tonalidade diferente do piso",
]
for i, t in enumerate(finds):
    y = 3.05 + i * 0.55
    rect(s, 6.4, y + 0.1, 0.11, 0.11, GOLD)
    text(s, 6.7, y, 5.9, 0.5, t, size=14)

# 10. Próximo passo
s = new_slide()
s.shapes.add_picture(os.path.join(ASSETS, "logo-dourado.png"), Inches(0.7), Inches(0.6), height=Inches(0.9))
text(s, 0.7, 1.9, 11.9, 1.0, "Vamos olhar a sua próxima entrega.", size=40, font=TITLE_FONT, bold=True)
gold_line(s, 0.7, 2.95, 1.4)
nxt = [("01", "Conversa de 20 minutos", "Como vocês entregam hoje e qual é a próxima assembleia."),
       ("02", "Visita técnica de 30 minutos", "Ao empreendimento, para definir áreas, sistemas e documentos."),
       ("03", "Proposta", "Escopo, entregáveis e cronograma a partir da data da assembleia.")]
for i, (n, t, b) in enumerate(nxt):
    card(s, 0.7 + i * 4.05, 3.3, 3.8, 2.35, t, b, num=n, title_size=16, body_size=13)
text(s, 0.7, 5.95, 7.5, 1.0, [
    [("Qualitas Engenharia  ", {"bold": True, "color": GOLD_LIGHT}), ("(62) 98406-2038  ·  WhatsApp (62) 4103-7507", {})],
    "atendimento@qualitasengenharia.com.br  ·  qualitasengenharia.com.br",
], size=13, space_after=4)
text(s, 8.4, 5.95, 4.3, 1.0, [
    [("Atendimento comercial", {"bold": True, "color": GOLD_LIGHT})],
    "Eng. Civil Aruak Junqueira",
], size=13, space_after=4)

prs.save(OUT)
print("ok", OUT)
