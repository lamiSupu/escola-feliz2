"""Junta voz (narração) aos vídeos da Escola Feliz, sem voltar a desenhar as imagens.
Uso: python3 narrate.py <video> <língua>   (língua: pt, en, fr, ln)
A voz é gerada com Kokoro (modelo livre). O lingala usa a pronúncia do kiswahili."""
import sys, json, subprocess, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro

V, L = sys.argv[1], sys.argv[2]
SUF = '' if L == 'pt' else '-' + L
MEDIA = '/home/claude/escola-feliz/media'
VOICE = {'pt': ('pt-br', 'pf_dora'), 'en': ('en-gb', 'bf_emma'), 'fr': ('fr-fr', 'ff_siwis'), 'ln': ('sw', 'pf_dora')}[L]
D = json.load(open('/home/claude/tts/tr.json'))
TR, CL = D['TR'], D['CL']
tr = lambda s: s if L == 'pt' else TR.get(L, {}).get(s, s)

# Frases ditas de outra forma (números e símbolos por extenso)
SAY = {
 'pt': {'3 + 2 = 5. Somar é juntar!': 'Três mais dois, igual a cinco. Somar é juntar!', 'Vamos contar: 1, 2, 3, 4, 5!': 'Vamos contar: um, dois, três, quatro, cinco!',
        '06:00 Acordar e fazer a cama.': 'Às seis horas: acordar e fazer a cama.', '07:00 Ir para a escola.': 'Às sete horas: ir para a escola.', '16:00 Fazer o trabalho de casa.': 'Às dezasseis horas: fazer o trabalho de casa.',
        '17:00 Brincar e ajudar em casa.': 'Às dezassete horas: brincar e ajudar em casa.', '19:00 Jantar com a família.': 'Às dezanove horas: jantar com a família.', '20:00 Hora de dormir. Boa noite!': 'Às vinte horas: hora de dormir. Boa noite!',
        '2 minutos, 2 vezes por dia!': 'Dois minutos, duas vezes por dia!', '5. Esfrega durante 20 segundos!': 'Cinco. Esfrega durante vinte segundos!', '6 passos para mãos limpas': 'Seis passos para mãos limpas'},
 'en': {'3 + 2 = 5. Adding is putting together!': 'Three plus two equals five. Adding is putting together!', "Let's count: 1, 2, 3, 4, 5!": "Let's count: one, two, three, four, five!",
        '06:00 Wake up and make the bed.': 'At six o\'clock: wake up and make the bed.', '07:00 Go to school.': 'At seven: go to school.', '16:00 Do homework.': 'At four in the afternoon: do homework.',
        '17:00 Play and help at home.': 'At five: play and help at home.', '19:00 Dinner with the family.': 'At seven in the evening: dinner with the family.', '20:00 Bedtime. Good night!': 'At eight: bedtime. Good night!',
        '2 minutes, twice a day!': 'Two minutes, twice a day!', '5. Scrub for 20 seconds!': 'Five. Scrub for twenty seconds!', '6 steps to clean hands': 'Six steps to clean hands'},
 'fr': {"3 + 2 = 5. Additionner, c'est réunir !": "Trois plus deux égale cinq. Additionner, c'est réunir !", 'Comptons : 1, 2, 3, 4, 5 !': 'Comptons : un, deux, trois, quatre, cinq !',
        '06:00 Se lever et faire son lit.': 'À six heures : se lever et faire son lit.', "07:00 Aller à l'école.": "À sept heures : aller à l'école.", '16:00 Faire ses devoirs.': 'À seize heures : faire ses devoirs.',
        '17:00 Jouer et aider à la maison.': 'À dix-sept heures : jouer et aider à la maison.', '19:00 Dîner en famille.': 'À dix-neuf heures : dîner en famille.', '20:00 Au lit. Bonne nuit !': 'À vingt heures : au lit. Bonne nuit !',
        '2 minutes, 2 fois par jour !': 'Deux minutes, deux fois par jour !', '5. Frotte pendant 20 secondes !': 'Cinq. Frotte pendant vingt secondes !', '6 étapes pour des mains propres': 'Six étapes pour des mains propres'},
 'ln': {'3 + 2 = 5. Kobakisa ezali kosangisa!': 'Misato na mibale, ezali mitano. Kobakisa ezali kosangisa!', 'Totanga: 1, 2, 3, 4, 5!': 'Totanga: moko, mibale, misato, minei, mitano!',
        '06:00 Kolamuka mpe kobongisa mbeto.': 'Ngonga motoba: kolamuka mpe kobongisa mbeto.', '07:00 Kokende na eteyelo.': 'Ngonga nsambo: kokende na eteyelo.', '16:00 Kosala mosala ya kelasi.': 'Ngonga minei ya mpokwa: kosala mosala ya kelasi.',
        '17:00 Kosakana mpe kosalisa na ndako.': 'Ngonga mitano ya mpokwa: kosakana mpe kosalisa na ndako.', '19:00 Kolia na libota.': 'Ngonga nsambo ya mpokwa: kolia na libota.', '20:00 Ngonga ya kolala. Butu malamu!': 'Ngonga mwambe ya butu: ngonga ya kolala. Butu malamu!',
        'Miniti 2, mbala 2 na mokolo!': 'Miniti mibale, mbala mibale na mokolo!', '5. Pangusa sekonde 20!': 'Mitano. Pangusa sekonde ntuku mibale!', 'Matambe 6 mpo na maboko ya peto': 'Matambe motoba mpo na maboko ya peto'},
}
say = lambda s: SAY[L].get(s, s)

def title(t, sub):
    a = tr(t).strip()
    return a + ('' if a[-1] in '!?.' else '.') + ' ' + tr(sub) + '.'
def end(line): return tr('Agora é a tua vez!') + ' ' + tr(line)

# deixas: (segundo em que começa, segundos disponíveis, texto mostrado)
def cues():
    if V == 'contas':
        c = [(0.4, 3.0, title('Vamos somar!', 'Contas com laranjas'))]
        for t0, slot, txt in [(0, 5, 'A Ana tem 3 laranjas.'), (5, 4.5, 'A avó dá-lhe mais 2 laranjas.'), (9.5, 1.5, 'Quantas laranjas tem agora?'), (11, 4.5, 'Vamos contar: 1, 2, 3, 4, 5!'), (15.5, 3.5, '3 + 2 = 5. Somar é juntar!')]:
            c.append((3.5 + t0 + .2, slot - .2, tr(txt)))
        c.append((22.5 + .4, 3.0, end('Faz mais contas na página Contas.')))
    elif V == 'maos':
        c = [(0.4, 3.0, title('Lavar as mãos', '6 passos para mãos limpas'))]
        steps = ['1. Molha as mãos com água limpa.', '2. Põe sabão e faz espuma.', '3. Esfrega as palmas das mãos.', '4. Entre os dedos e as unhas.', '5. Esfrega durante 20 segundos!', '6. Passa por água e seca bem.']
        c += [(3.5 + 4.5 * i + .2, 4.2, tr(s)) for i, s in enumerate(steps)]
        c.append((30.5 + .4, 3.5, end('Antes de comer e depois da casa de banho.')))
    elif V == 'dentes':
        c = [(0.4, 3.0, title('Escovar os dentes', 'Um sorriso brilhante'))]
        dt = ['Pasta do tamanho de uma ervilha.', 'Dentes de cima, por fora.', 'Dentes de baixo, por fora.', 'Por dentro e onde mastigamos.', 'Escova a língua devagarinho.', '2 minutos, 2 vezes por dia!']
        c += [(3.5 + 4 * i + .2, 3.7, tr(s)) for i, s in enumerate(dt)]
        c.append((27.5 + .4, 3.0, end('De manhã e antes de dormir.')))
    elif V == 'magicas':
        c = [(0.4, 3.0, title('Palavras mágicas', 'Respeitar os pais'))]
        mw = [('Quando pedes alguma coisa…', 'Por favor'), ('Quando alguém te ajuda…', 'Obrigado!'), ('Quando fizeste asneira…', 'Desculpa.'), ('Quando queres passar…', 'Com licença.'), ('Quando chegas a casa…', 'Boa tarde, mãe!')]
        c += [(3.5 + 4.5 * i + .2, 4.2, tr(a).rstrip('…') + '… ' + tr(b)) for i, (a, b) in enumerate(mw)]
        c.append((26 + .4, 3.0, end('Por favor, obrigado, desculpa, com licença.')))
    elif V == 'cores':
        c = [(0.4, 3.0, title('As cores', 'Português, inglês e francês'))]
        LI = {'pt': 0, 'en': 1, 'fr': 2, 'ln': 3}[L]
        LN = {'pt': ['português', 'inglês', 'francês', 'lingala'], 'en': ['Portuguese', 'English', 'French', 'Lingala'], 'fr': ['portugais', 'anglais', 'français', 'lingala'], 'ln': ['portugais', 'anglais', 'français', 'lingala']}[L]
        oth = [2, 0] if L == 'ln' else [x for x in [0, 1, 2] if x != LI]
        for i, col in enumerate(CL):
            w = col[LI][0].upper() + col[LI][1:]; x = col[oth[0]]
            txt = {'pt': f'{w} em {LN[oth[0]]} é {x}.', 'en': f'{w} in {LN[oth[0]]} is {x}.', 'fr': f'{w} en {LN[oth[0]]} se dit {x}.', 'ln': f'{w} na {LN[oth[0]]} ezali {x}.'}[L]
            c.append((3.5 + 3.5 * i + .5, 3.0, txt))
        c.append((24.5 + .4, 3.0, end('Joga com os cartões na página Línguas.')))
    elif V == 'dia':
        c = [(0.4, 3.0, title('O meu dia', 'Horário de estudo e de dormir'))]
        day = ['06:00 Acordar e fazer a cama.', '07:00 Ir para a escola.', '16:00 Fazer o trabalho de casa.', '17:00 Brincar e ajudar em casa.', '19:00 Jantar com a família.', '20:00 Hora de dormir. Boa noite!']
        c += [(3.5 + 4.2 * i + .2, 3.9, tr(s)) for i, s in enumerate(day)]
        c.append((28.5 + .4, 3.0, end('Organiza o teu dia na página Horário.')))
    return c

def music(d, seed):  # a mesma música dos vídeos, mais baixa
    sr = 44100; n = int(d * sr); out = np.zeros(n); rng = np.random.default_rng(seed)
    bpm = 108; beat = 60 / bpm; scale = [0, 2, 4, 7, 9, 12, 14, 16]; root = 60 + int(rng.integers(0, 5))
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    def note(t0, dur, midi, vol, kind='tri'):
        i0 = int(t0 * sr); Ln = int(dur * sr)
        if i0 >= n: return
        Ln = min(Ln, n - i0); tt = np.arange(Ln) / sr; ph = f(midi) * tt
        w = 2 * np.abs(2 * (ph % 1) - 1) - 1 if kind == 'tri' else np.sin(2 * np.pi * ph)
        env = np.minimum(1, tt / 0.01) * np.exp(-tt * (3.2 if kind == 'tri' else 1.2)); out[i0:i0 + Ln] += w * env * vol
    prog = [0, 5, 7, 4]; t = 0; bar = 0; phrase = [scale[int(x)] for x in rng.integers(0, len(scale), 8)]
    while t < d:
        ch = prog[bar % 4]
        for iv in [0, 4, 7]: note(t, beat * 4, root - 12 + ch + iv, .05, 'sin')
        note(t, beat * 1.8, root - 24 + ch, .12, 'sin'); note(t + beat * 2, beat * 1.8, root - 24 + ch + 7, .1, 'sin')
        for s in range(8):
            if (bar * 8 + s) % 3 != 2: note(t + s * beat / 2, beat * .6, root + phrase[(s + bar * 3) % 8] + (ch if s % 4 == 0 else 0) % 12, .09)
        t += beat * 4; bar += 1
    fade = np.ones(n); a = int(.8 * sr); fade[:a] = np.linspace(0, 1, a); b = int(1.5 * sr); fade[-b:] = np.linspace(1, 0, b)
    out = out * fade; return out / np.max(np.abs(out))

src = f'{MEDIA}/{V}{SUF}.mp4'
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
SR = 44100; voice = np.zeros(int(dur * SR) + SR)
k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
report = []
for t0, slot, text in cues():
    spoken = say(text); speed = 1.0
    for _ in range(3):
        s, sr = k.create(spoken, voice=VOICE[1], speed=speed, lang=VOICE[0])
        d = len(s) / sr
        if d <= slot or speed >= 1.35: break
        speed = min(1.35, speed * d / slot + .02)
    x = np.interp(np.arange(int(d * SR)) / SR, np.arange(len(s)) / sr, s)
    i0 = int(t0 * SR); voice[i0:i0 + len(x)] += x[:len(voice) - i0]
    report.append(f'{t0:5.1f}s {d:4.1f}/{slot:.1f}s x{speed:.2f} {spoken}')
voice = voice[:int(dur * SR)]
voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.95
mus = music(dur, sum(map(ord, V)))[:len(voice)]
env = np.convolve((np.abs(voice) > .02).astype(float), np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
mix = voice + mus * (0.30 - 0.18 * np.clip(env * 3, 0, 1))  # a música baixa quando a voz fala
mix = mix / np.max(np.abs(mix)) * 0.97
wav = f'/tmp/nar_{V}{SUF}.wav'; sf.write(wav, mix, SR)
tmp = f'/tmp/nar_{V}{SUF}.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, src)
print(V, L, 'pronto\n  ' + '\n  '.join(report))
