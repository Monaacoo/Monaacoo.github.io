# Boneco em pixel art do Lucas. Cada caractere = 1 pixel.
PAL = {
  'h': '#2a1c15',  # cabelo
  'H': '#4a3226',  # brilho do cabelo
  's': '#e6b088',  # pele
  'S': '#c98f68',  # sombra da pele
  'e': '#15181c',  # olho
  'w': '#ffffff',  # brilho do olho
  'm': '#2a1c15',  # bigode
  'o': '#b0614f',  # boca
  't': '#f2f4f6',  # camiseta
  'T': '#c9d2da',  # sombra da camiseta
  'l': '#2dd4bf',  # cordão do crachá
  'c': '#93a1b0',  # crachá
  'k': '#1b232c',  # notebook
  'K': '#2c3846',  # borda do notebook
  'g': '#2dd4bf',  # logo </> do notebook
  'd': '#26303b',  # mesa
  'D': '#33404e',  # borda da mesa
}
W = 32
def linha(esq, meio, total=W):
    s = '.' * esq + meio
    return (s + '.' * (total - len(s)))[:total]

def camisa(linha_y, ini, fim, cordao, cracha=None):
    # linha da camiseta de 'ini' a 'fim' (exclusivo), sombra nas bordas
    row = ['.'] * W
    for x in range(ini, fim): row[x] = 't'
    row[ini] = 'T'; row[fim - 1] = 'T'
    for x in cordao: row[x] = 'l'
    if cracha:
        for x in range(cracha[0], cracha[1] + 1): row[x] = 'c'
    return ''.join(row)

def face(rosto, orelhas=False):
    # rosto com 16 px nas colunas 8..23
    assert len(rosto) == 16, rosto
    if orelhas:
        return '.' * 7 + 'S' + rosto + 'S' + '.' * 7
    return '.' * 8 + rosto + '.' * 8

corpo = [
  linha(11, 'hhhhhhhhhh'),
  linha(9,  'hhHHhhhhhhhhhh'),
  linha(8,  'hhHHHhhhhhhhhhhh'),
  linha(8,  'hhhhhhhhhhhhhhhh'),
  face('hhssssssssssshhh'),
  face('hsssssssssssssSh'),
  face('ss' + 'hhh' + 'ssssss' + 'hhh' + 's' + 'S'),
  face('sss' + 'ew' + 'ssssss' + 'ew' + 'ss' + 'S', orelhas=True),
  face('sss' + 'ee' + 'ssssss' + 'ee' + 'ss' + 'S', orelhas=True),
  face('sssssss' + 'SS' + 'ssssss' + 'S'),
  face('sssss' + 'mmmmmm' + 'ssss' + 'S'),
  face('ssssss' + 'oooo' + 'sssss' + 'S'),
  face('.' + 'S' + 'ssssssssssss' + 'S' + '.'),
  face('..' + 'SSssssssssSS' + '..'),
  face('.....' + 'SssssS' + '.....'),
  face('....' + 'tt' + 'SssS' + 'tt' + '....'),
  camisa(16, 5, 27, [12, 19]),
  camisa(17, 4, 28, [12, 19]),
  camisa(18, 4, 28, [13, 18]),
  camisa(19, 4, 28, [14, 17]),
  camisa(20, 4, 28, [15, 16]),
  camisa(21, 4, 28, [], cracha=(14, 17)),
]
# notebook (tampa virada para quem olha) e mesa
note = [
  linha(5,  'KKKKKKKKKKKKKKKKKKKKKK'),
  linha(5,  'KkkkkkkkkkkkkkkkkkkkkK'),
  linha(5,  'KkkkkkkkkkkkkkkkkkkkkK'),
  linha(5,  'KkkkkkkkkgkkkgkkkkkkkK'),
  linha(5,  'KkkkkkkkgkkkgkgkkkkkkK'),
  linha(5,  'KkkkkkkgkkkkgkkgkkkkkK'),
  linha(5,  'KkkkkkkkgkkgkkgkkkkkkK'),
  linha(5,  'KkkkkkkkkgkgkkkkkkkkkK'),
  linha(5,  'KkkkkkkkkkkkkkkkkkkkkK'),
  linha(2,  'DDDDDDDDDDDDDDDDDDDDDDDDDDDD'),
  linha(2,  'dddddddddddddddddddddddddddd'),
]
# mãos: duas posições para a animação de digitar
maos_a = {(22, 3): 's', (22, 4): 's', (22, 27): 's', (22, 28): 's', (23, 3): 'S', (23, 4): 's', (23, 27): 's', (23, 28): 'S'}
maos_b = {(23, 3): 's', (23, 4): 's', (23, 27): 's', (23, 28): 's', (24, 3): 'S', (24, 4): 's', (24, 27): 's', (24, 28): 'S'}
# braços (ombro até a mão), fixos
bracos = {(r, 4): 'T' for r in range(17, 22)} | {(r, 27): 'T' for r in range(17, 22)}

grade = corpo + note
for r in grade: assert len(r) == W, (len(r), r)
ALT = len(grade)

def rects(celulas, classe=''):
    out = []
    for (y, x), ch in sorted(celulas.items()):
        out.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PAL[ch]}"/>')
    return f'<g class="{classe}">' + ''.join(out) + '</g>'

base = {}
for y, row in enumerate(grade):
    for x, ch in enumerate(row):
        if ch != '.': base[(y, x)] = ch
base |= bracos

def svg():
    return (f'<svg class="pixel-lucas" viewBox="0 0 {W} {ALT}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" role="img" aria-label="Lucas em pixel art digitando no notebook">'
            + rects(base) + rects(maos_a, 'mao-a') + rects(maos_b, 'mao-b') + '</svg>')

if __name__ == '__main__':
    open('boneco.svg', 'w').write(svg())
    print(W, ALT)
