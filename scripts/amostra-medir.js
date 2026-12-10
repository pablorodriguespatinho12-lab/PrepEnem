// Roda DENTRO do navegador (ver amostra-para-lousa.mts): devolve as cenas da lousa (400 x 280).
(() => {
  const secoes = [...document.querySelectorAll('section')];
  const nomes = [];
  for (const [nome, quantas] of B) for (let i = 0; i < quantas; i++) nomes.push(nome);

  const corDe = (rgb) => {
    const [r, g, b] = (rgb.match(/[\d.]+/g) || [0, 0, 0]).map(Number);
    if (r > 150 && g < 100 && b < 100) return 'vermelho';
    if (r > 180 && g > 130 && b < 160) return 'amarelo';
    if (g > 110 && r < 100 && b < 120) return 'verde';
    if (b > 150 && r < 100) return 'azul';
    if (r > 100 && Math.abs(r - b) < 70 && Math.abs(r - g) < 30) return 'cinza';
    return 'tinta';
  };
  // Cor de preenchimento do papel → cor da lousa (null = sem pintura ou branco).
  const fundoDe = (rgb) => {
    if (!rgb || rgb === 'none' || /rgba\([^)]*,\s*0\)$/.test(rgb)) return null;
    const [r, g, b] = rgb.match(/[\d.]+/g).map(Number);
    if (r > 230 && g > 230 && b > 220) return null;
    if (r > 200 && g > 170 && b < 160) return 'amarelo';
    if (b > 200 && r > 150) return 'azulClaro';
    // Verde claro virava cinza escuro e escondia o rótulo (10/12/2026).
    if (g > 200 && g > r && g > b) return 'verdeClaro';
    // Cor clara sem par na lousa (rosa) virava preto e tampava o desenho (08/12/2026).
    const cor = corDe(rgb);
    return cor === 'tinta' && Math.min(r, g, b) > 140 ? 'amarelo' : cor;
  };
  const visivel = (rgb) => rgb && rgb !== 'none' && !/rgba\([^)]*,\s*0\)$/.test(rgb);

  return secoes.slice(1).map((secao, i) => {
    secoes.forEach((s) => (s.style.display = s === secao ? 'block' : 'none'));
    secao.style.height = 'auto';
    const itens = []; // em px da página; escala no fim

    // 1. Texto: palavra por palavra, juntando as vizinhas de mesma linha e estilo.
    const andar = document.createTreeWalker(secao, NodeFilter.SHOW_TEXT);
    let no;
    // A linha segue de um nó para o outro quando só o negrito os separa: medidos à parte, os pedaços se
    // encostavam no site ("volumeaumenta", "danormal", 08/12/2026).
    let atual = null;
    let caixaDaLinha = null;
    while ((no = andar.nextNode())) {
      const pai = no.parentElement;
      const estilo = getComputedStyle(pai);
      const noSvg = pai instanceof SVGElement;
      const escalaSvg = noSvg ? pai.getScreenCTM().a : 1;
      const tam = parseFloat(estilo.fontSize) * escalaSvg;
      if (tam < 4) continue;
      const cor = corDe(noSvg ? estilo.fill : estilo.color);
      const caixa = noSvg ? pai : pai.closest(':not(b):not(strong)');
      if (caixa !== caixaDaLinha || (atual && (atual.tam !== tam || atual.cor !== cor))) atual = null;
      caixaDaLinha = caixa;
      for (const m of no.textContent.matchAll(/\S+/g)) {
        const faixa = document.createRange();
        faixa.setStart(no, m.index);
        faixa.setEnd(no, m.index + m[0].length);
        const r = faixa.getBoundingClientRect();
        const espaco = atual && r.left - atual.dir < 1 ? '' : ' ';
        const mesmaLinha = atual && Math.abs(atual.top - r.top) < 3;
        if (mesmaLinha && (atual.s + espaco + m[0]).length <= 80) { // 80 = limite do porteiro
          atual.s += espaco + m[0];
          atual.dir = r.right;
        } else {
          // linha maior que o limite: uma metade cola à direita e a outra à esquerda, e o espaço fica
          if (mesmaLinha) atual.ancora = 'end';
          atual = { k: 'tx', s: m[0], top: r.top, alt: r.height, esq: r.left, dir: r.right, tam, cor, ancora: mesmaLinha ? 'start' : 'middle' };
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
      if (el.tagName === 'line') itens.push({ k: 'linha', a: p(n('x1'), n('y1')), b: p(n('x2'), n('y2')), cor, grossa: parseFloat(e.strokeWidth) >= 4 });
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
        // pintura quase transparente (área "proibido"): só o contorno na cor dela, senão tampa a letra
        const alfa = Number((e.fill.match(/[\d.]+/g) || [])[3] ?? 1);
        const clara = alfa * parseFloat(e.fillOpacity) * parseFloat(e.opacity) < 0.4;
        if (clara && fundoDe(e.fill)) itens.push({ k: 'caixa', ...caixa, cor: fundoDe(e.fill) });
        else if (fundoDe(e.fill)) itens.unshift({ k: 'hl', ...caixa, cor: fundoDe(e.fill) });
        if (visivel(e.stroke)) itens.push({ k: 'caixa', ...caixa, cor });
        else if (!clara) itens.push({ k: 'caixa', ...caixa, cor: 'tinta' });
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

    // Formas pintadas que não são retângulo (losango, bolinha): guardadas para virar riscos largos.
    for (const el of secao.querySelectorAll('svg polygon, svg circle, svg path')) {
      const cor = fundoDe(getComputedStyle(el).fill);
      if (!cor || (el.tagName === 'path' && !/z/i.test(el.getAttribute('d')))) continue;
      const m = el.getScreenCTM();
      const p = (x, y) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f];
      let v;
      if (el.tagName === 'circle') {
        const [cx, cy, r] = ['cx', 'cy', 'r'].map((a) => Number(el.getAttribute(a)));
        v = Array.from({ length: 16 }, (_, j) => p(cx + r * Math.cos((j * Math.PI) / 8), cy + r * Math.sin((j * Math.PI) / 8)));
      } else {
        const n = (el.getAttribute('points') || el.getAttribute('d')).match(/-?[\d.]+/g).map(Number);
        v = Array.from({ length: n.length / 2 }, (_, j) => p(n[2 * j], n[2 * j + 1]));
      }
      // depois das caixas pintadas, senão o quadrado cobre o círculo (10/12/2026)
      itens.splice(itens.findLastIndex((x) => x.k === 'hl') + 1, 0, { k: 'cheio', v, cor });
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
      if (grupo.length !== (xs2.length - 1) * (ys2.length - 1)) continue; // forma irregular (o lago): fica peça a peça
      const pintadas = itens.filter((it) => it.k === 'hl' && grupo.some((c) => c.x === it.x && c.y === it.y));
      for (const velho of [...grupo, ...pintadas]) itens.splice(itens.indexOf(velho), 1);
      // pintura: vizinhas da mesma linha e cor viram uma faixa só (grade pintada em parte, 54 quadradinhos)
      const faixas = [];
      for (const p of [...pintadas].sort((a, b) => a.y - b.y || a.x - b.x)) {
        const f = faixas.at(-1);
        if (f && f.cor === p.cor && Math.abs(f.y - p.y) < 1 && Math.abs(f.x + f.w - p.x) < 1) f.w = p.x + p.w - f.x;
        else faixas.push({ ...p });
      }
      itens.unshift(...faixas);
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
      else if (it.k === 'cheio') for (const [x, y] of it.v) { xs.push(x); ys.push(y); }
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

    // Riscos horizontais de 6 de largura, a cada 5, dentro da forma.
    const riscos = (v) => {
      const pts = v.map(([x, y]) => [X(x), Y(y)]);
      const topo = Math.min(...pts.map((q) => q[1]));
      const base = Math.max(...pts.map((q) => q[1]));
      const partes = [''];
      for (let y = topo + Math.min(3, (base - topo) / 2); y <= base - 2; y += 5) {
        const cortes = [];
        pts.forEach(([ax, ay], j) => {
          const [bx, by] = pts[(j + 1) % pts.length];
          if ((ay <= y && by > y) || (by <= y && ay > y)) cortes.push(ax + ((y - ay) / (by - ay)) * (bx - ax));
        });
        cortes.sort((a, b) => a - b);
        if (cortes.length < 2) continue;
        const [e, d] = [cortes[0], cortes.at(-1)];
        const folga = Math.min(3, (d - e) / 2);
        const traco = `M${arred(e + folga)} ${arred(y)} L${arred(d - folga)} ${arred(y)} `;
        if ((partes.at(-1) + traco).length > 240) partes.push('');
        partes[partes.length - 1] += traco;
      }
      return partes.filter(Boolean).map((d) => d.trim());
    };

    // Caminho maior que o limite do porteiro (grade, curva de onda): vários, cada um começando onde o outro parou.
    const partir = (d) => {
      if (d.length <= 240) return [d];
      const inicio = d.match(/^M(-?[\d.]+ -?[\d.]+)/)[1];
      const partes = [''];
      let ponto = inicio;
      for (const cmd of d.replace(/ Z$/, ` L${inicio}`).match(/[MLQC][^MLQC]+/g)) {
        const c = cmd.trim();
        if ((partes.at(-1) + ' ' + c).length > 240) partes.push(c.startsWith('M') ? '' : `M${ponto}`);
        partes[partes.length - 1] = `${partes.at(-1)} ${c}`.trim();
        ponto = c.slice(1).trim().split(/\s+/).slice(-2).join(' ');
      }
      return partes;
    };

    const desenho = itens.flatMap((it, j) => {
      const t = arred(0.2 + j * passo);
      if (it.k === 'cheio') return riscos(it.v).map((d) => ({ k: 'caminho', d, cor: it.cor, t, larg: 6 }));
      if (it.k === 'tx') return { k: 'tx', s: it.s, x: X(it.ancora === 'start' ? it.esq : it.ancora === 'end' ? it.dir : (it.esq + it.dir) / 2), y: Y(it.top + it.alt * 0.74), tam: arred(it.tam * k), cor: it.cor, ancora: it.ancora, t };
      if (it.k === 'linha' && it.grossa) return { k: 'caminho', d: `M${X(it.a[0])} ${Y(it.a[1])} L${X(it.b[0])} ${Y(it.b[1])}`, cor: it.cor, t, larg: 6 };
      if (it.k === 'linha') return { k: 'linha', x1: X(it.a[0]), y1: Y(it.a[1]), x2: X(it.b[0]), y2: Y(it.b[1]), cor: it.cor, t };
      if (it.k === 'circ') return { k: 'circ', cx: X(it.c[0]), cy: Y(it.c[1]), r: arred(it.r * k), cor: it.cor, t };
      if (it.k === 'caminho') {
        const d = it.pontos.map(([c, ...pares]) => c + pares.map(([x, y]) => `${X(x)} ${Y(y)}`).join(' ')).join(' ') + (it.fecha ? ' Z' : '');
        return partir(d).map((p) => ({ k: 'caminho', d: p, cor: it.cor, t, larg: 2 }));
      }
      return { k: it.k, x: X(it.x), y: Y(it.y), w: arred(it.w * k), h: arred(it.h * k), cor: it.cor, t };
    });

    const pequena = desenho.filter((d) => d.k === 'tx' && d.tam < 10).length;
    if (desenho.length > 140) throw new Error(`tela ${i + 2}: ${desenho.length} desenhos, o porteiro corta em 140`);
    const longo = desenho.find((d) => d.k === 'caminho' && d.d.length > 240);
    if (longo) throw new Error(`tela ${i + 2}: caminho com ${longo.d.length} letras, o porteiro corta em 240`);
    if (pequena) console.warn(`tela ${i + 2}: ${pequena} textos abaixo de 10`);
    return { tipo: 'lousa', bloco: nomes[i + 1], fala: [[0.2, secao.querySelector('h2').textContent.trim()]], desenho };
  });
})()
