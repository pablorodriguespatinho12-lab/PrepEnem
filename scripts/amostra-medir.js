// Roda DENTRO do navegador (ver amostra-para-lousa.mts): devolve as cenas da lousa (400 x 280).
(() => {
  const secoes = [...document.querySelectorAll('section')];
  const nomes = [];
  for (const [nome, quantas] of B) for (let i = 0; i < quantas; i++) nomes.push(nome);

  const corDe = (rgb) => {
    const [r, g, b] = (rgb.match(/[\d.]+/g) || [0, 0, 0]).map(Number);
    if (r > 150 && g < 100 && b < 100) return 'vermelho';
    if (g > 110 && r < 100 && b < 120) return 'verde';
    if (b > 150 && r < 100) return 'azul';
    if (r > 100 && Math.abs(r - b) < 70 && Math.abs(r - g) < 30) return 'cinza';
    return 'tinta';
  };
  const visivel = (rgb) => rgb && rgb !== 'none' && !/rgba\([^)]*,\s*0\)$/.test(rgb);

  return secoes.slice(1).map((secao, i) => {
    secoes.forEach((s) => (s.style.display = s === secao ? 'block' : 'none'));
    secao.style.height = 'auto';
    const itens = []; // em px da página; escala no fim

    // 1. Texto: palavra por palavra, juntando as vizinhas de mesma linha e estilo.
    const andar = document.createTreeWalker(secao, NodeFilter.SHOW_TEXT);
    let no;
    while ((no = andar.nextNode())) {
      const pai = no.parentElement;
      const estilo = getComputedStyle(pai);
      const noSvg = pai instanceof SVGElement;
      const escalaSvg = noSvg ? pai.getScreenCTM().a : 1;
      const tam = parseFloat(estilo.fontSize) * escalaSvg;
      if (tam < 4) continue;
      const cor = corDe(noSvg ? estilo.fill : estilo.color);
      let atual = null;
      for (const m of no.textContent.matchAll(/\S+/g)) {
        const faixa = document.createRange();
        faixa.setStart(no, m.index);
        faixa.setEnd(no, m.index + m[0].length);
        const r = faixa.getBoundingClientRect();
        if (atual && Math.abs(atual.top - r.top) < 3 && (atual.s + ' ' + m[0]).length <= 70) {
          atual.s += ' ' + m[0];
          atual.dir = r.right;
        } else {
          atual = { k: 'tx', s: m[0], top: r.top, alt: r.height, esq: r.left, dir: r.right, tam, cor };
          itens.push(atual);
        }
      }
    }

    // 2. Desenho do SVG.
    for (const el of secao.querySelectorAll('svg line, svg rect, svg circle, svg path, svg polygon, svg polyline')) {
      const m = el.getScreenCTM();
      const p = (x, y) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f];
      const e = getComputedStyle(el);
      const cor = corDe(e.stroke);
      const n = (a) => Number(el.getAttribute(a));
      if (el.tagName === 'line') itens.push({ k: 'linha', a: p(n('x1'), n('y1')), b: p(n('x2'), n('y2')), cor });
      else if (el.tagName === 'polygon' || el.tagName === 'polyline') {
        const v = el.getAttribute('points').match(/-?[\d.]+/g).map(Number);
        const pontos = [];
        for (let j = 0; j < v.length; j += 2) pontos.push([j ? 'L' : 'M', p(v[j], v[j + 1])]);
        itens.push({ k: 'caminho', pontos, fecha: el.tagName === 'polygon', cor: visivel(e.stroke) ? cor : 'tinta' });
      }
      else if (el.tagName === 'circle') itens.push({ k: 'circ', c: p(n('cx'), n('cy')), r: n('r') * m.a, cor });
      else if (el.tagName === 'rect') {
        const [x, y] = p(n('x'), n('y'));
        const caixa = { x, y, w: n('width') * m.a, h: n('height') * m.d };
        if (visivel(e.fill)) itens.unshift({ k: 'hl', ...caixa });
        itens.push({ k: 'caixa', ...caixa, cor: visivel(e.stroke) ? cor : 'tinta' });
      } else {
        const d = el.getAttribute('d');
        if (/[^MLQCZ\d\s.,-]/.test(d)) throw new Error(`tela ${i + 2}: caminho não suportado: ${d}`);
        // cada comando leva seus pares x y, já convertidos para a página
        const pontos = [...d.matchAll(/([MLQC])([^MLQCZ]+)/g)].map((q) => {
          const n2 = q[2].match(/-?[\d.]+/g).map(Number);
          const pares = [];
          for (let j = 0; j < n2.length; j += 2) pares.push(p(n2[j], n2[j + 1]));
          return [q[1], ...pares];
        });
        itens.push({ k: 'caminho', pontos, fecha: /Z/.test(d), cor });
      }
    }

    // 2b. Muitos quadradinhos iguais e encostados viram 1 fundo + 2 caminhos (o porteiro corta em 60).
    const pecas = itens.filter((it) => it.k === 'caixa' && it.w > 0);
    const tamanho = (c) => `${Math.round(c.w)}x${Math.round(c.h)}`;
    const encosta = (a, b) => Math.abs(a.x - b.x) <= a.w + 1 && Math.abs(a.y - b.y) <= a.h + 1;
    const livres = new Set(pecas);
    for (const semente of pecas) {
      if (!livres.delete(semente)) continue;
      const grupo = [semente];
      for (const atual of grupo)
        for (const outra of livres)
          if (tamanho(outra) === tamanho(semente) && encosta(atual, outra)) { livres.delete(outra); grupo.push(outra); }
      if (grupo.length < 6) continue;
      const bordas = (v) => [...new Set(v.map((n) => Math.round(n)))].sort((a, b) => a - b);
      const xs2 = bordas(grupo.flatMap((c) => [c.x, c.x + c.w]));
      const ys2 = bordas(grupo.flatMap((c) => [c.y, c.y + c.h]));
      const [e2, d2, t2, b2] = [xs2[0], xs2.at(-1), ys2[0], ys2.at(-1)];
      const pintadas = itens.filter((it) => it.k === 'hl' && grupo.some((c) => c.x === it.x && c.y === it.y));
      if (pintadas.length && pintadas.length !== grupo.length) continue; // pintura parcial: fica peça a peça
      for (const velho of [...grupo, ...pintadas]) itens.splice(itens.indexOf(velho), 1);
      if (pintadas.length) itens.unshift({ k: 'hl', x: e2, y: t2, w: d2 - e2, h: b2 - t2 });
      itens.push({ k: 'caminho', cor: semente.cor, pontos: xs2.flatMap((x) => [['M', [x, t2]], ['L', [x, b2]]]) });
      itens.push({ k: 'caminho', cor: semente.cor, pontos: ys2.flatMap((y) => [['M', [e2, y]], ['L', [d2, y]]]) });
    }

    // 3. Bordas do HTML (fração, tracejado, alternativa certa), cortes e raiz.
    for (const el of secao.querySelectorAll('*')) {
      if (el instanceof SVGElement) continue;
      const e = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      const lados = ['Top', 'Right', 'Bottom', 'Left'].map(
        (l) => parseFloat(e[`border${l}Width`]) > 0 && visivel(e[`border${l}Color`]),
      );
      if (lados.every(Boolean)) itens.push({ k: 'caixa', x: r.left, y: r.top, w: r.width, h: r.height, cor: corDe(e.borderTopColor) });
      else {
        if (lados[0]) itens.push({ k: 'linha', a: [r.left, r.top], b: [r.right, r.top], cor: corDe(e.borderTopColor) });
        if (lados[2]) itens.push({ k: 'linha', a: [r.left, r.bottom], b: [r.right, r.bottom], cor: corDe(e.borderBottomColor) });
      }
      if (el.classList.contains('corta')) itens.push({ k: 'linha', a: [r.left - 2, r.bottom - r.height * 0.25], b: [r.right + 2, r.top + r.height * 0.25], cor: 'vermelho' });
      if (el.classList.contains('rz')) {
        const cor = el.classList.contains('corta') ? 'vermelho' : 'tinta';
        itens.push({ k: 'caminho', cor, pontos: [['M', [r.left, r.top + r.height * 0.6]], ['L', [r.left + 6, r.top + r.height * 0.55]], ['L', [r.left + 10, r.bottom - 2]], ['L', [r.left + 17, r.top]]] });
      }
    }

    // 4. Encaixa o conteúdo na lousa de 400 x 280, sem passar de 0,8 (letra gigante cansa).
    const xs = [];
    const ys = [];
    for (const it of itens) {
      if (it.k === 'tx') { xs.push(it.esq, it.dir); ys.push(it.top, it.top + it.alt); }
      else if (it.k === 'linha') { xs.push(it.a[0], it.b[0]); ys.push(it.a[1], it.b[1]); }
      else if (it.k === 'circ') { xs.push(it.c[0] - it.r, it.c[0] + it.r); ys.push(it.c[1] - it.r, it.c[1] + it.r); }
      else if (it.k === 'caminho') for (const [, ...pares] of it.pontos) for (const [x, y] of pares) { xs.push(x); ys.push(y); }
      else { xs.push(it.x, it.x + it.w); ys.push(it.y, it.y + it.h); }
    }
    const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
    const k = Math.min(0.8, 388 / (x1 - x0), 268 / (y1 - y0));
    const arred = (v) => Math.round(v * 10) / 10;
    const X = (v) => arred(200 + (v - (x0 + x1) / 2) * k);
    const Y = (v) => arred(140 + (v - (y0 + y1) / 2) * k);
    const passo = 2.4 / Math.max(1, itens.length);

    const desenho = itens.map((it, j) => {
      const t = arred(0.2 + j * passo);
      if (it.k === 'tx') return { k: 'tx', s: it.s, x: X((it.esq + it.dir) / 2), y: Y(it.top + it.alt * 0.74), tam: arred(it.tam * k), cor: it.cor, ancora: 'middle', t };
      if (it.k === 'linha') return { k: 'linha', x1: X(it.a[0]), y1: Y(it.a[1]), x2: X(it.b[0]), y2: Y(it.b[1]), cor: it.cor, t };
      if (it.k === 'circ') return { k: 'circ', cx: X(it.c[0]), cy: Y(it.c[1]), r: arred(it.r * k), cor: it.cor, t };
      if (it.k === 'caminho') return { k: 'caminho', d: it.pontos.map(([c, ...pares]) => c + pares.map(([x, y]) => `${X(x)} ${Y(y)}`).join(' ')).join(' ') + (it.fecha ? ' Z' : ''), cor: it.cor, t, larg: 2 };
      return { k: it.k, x: X(it.x), y: Y(it.y), w: arred(it.w * k), h: arred(it.h * k), ...(it.k === 'caixa' ? { cor: it.cor } : {}), t };
    });

    const pequena = desenho.filter((d) => d.k === 'tx' && d.tam < 10).length;
    if (desenho.length > 60) throw new Error(`tela ${i + 2}: ${desenho.length} desenhos, o porteiro corta em 60`);
    const longo = desenho.find((d) => d.k === 'caminho' && d.d.length > 240);
    if (longo) throw new Error(`tela ${i + 2}: caminho com ${longo.d.length} letras, o porteiro corta em 240`);
    if (pequena) console.warn(`tela ${i + 2}: ${pequena} textos abaixo de 10`);
    return { tipo: 'lousa', bloco: nomes[i + 1], fala: [[0.2, secao.querySelector('h2').textContent.trim()]], desenho };
  });
})()
