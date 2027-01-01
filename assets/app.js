'use strict';

(function () {
  const $ = (id) => document.getElementById(id);

  /* ---------- armazenamento ---------- */
  const PREFIXO = 'ingles-itot:';
  const guarda = {
    ler(chave, padrao) {
      try {
        const v = localStorage.getItem(PREFIXO + chave);
        return v === null ? padrao : JSON.parse(v);
      } catch { return padrao; }
    },
    gravar(chave, valor) {
      try { localStorage.setItem(PREFIXO + chave, JSON.stringify(valor)); } catch { /* modo privado ou cota */ }
    },
    apagar(chave) {
      try { localStorage.removeItem(PREFIXO + chave); } catch { /* idem */ }
    },
    zerar() {
      try {
        Object.keys(localStorage)
          .filter((k) => k.startsWith(PREFIXO))
          .forEach((k) => localStorage.removeItem(k));
      } catch { /* idem */ }
    }
  };

  /* ---------- DOM (texto sempre via textContent / nós de texto) ---------- */
  function el(tag, attrs, ...filhos) {
    const no = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') no.className = v;
      else no.setAttribute(k, v === true ? '' : v);
    }
    for (const f of filhos) if (f !== null && f !== undefined && f !== false) no.append(f);
    return no;
  }

  /* ---------- Markdown ---------- */
  function emLinha(texto) {
    const frag = document.createDocumentFragment();
    const re = /`([^`]+)`|\*\*(?=\S)([\s\S]*?\S)\*\*(?!\*)|\*(?=[^\s*])((?:\*\*[^*]+\*\*|[^*])*?)(?<=\S)\*|\\([\\`*_|#>\-])/g;
    let fim = 0;
    let m;
    const achados = [];
    while ((m = re.exec(texto))) achados.push(m);
    for (m of achados) {
      frag.append(texto.slice(fim, m.index));
      if (m[1] !== undefined) frag.append(el('code', null, m[1]));
      else if (m[2] !== undefined) frag.append(el('strong', null, emLinha(m[2])));
      else if (m[3] !== undefined) frag.append(el('em', null, emLinha(m[3])));
      else frag.append(m[4]);
      fim = m.index + m[0].length;
    }
    frag.append(texto.slice(fim));
    return frag;
  }

  const RE_TITULO = /^(#{1,3})\s+(.*)$/;
  const RE_ITEM = /^\s*(?:([-*+])|(\d+)[.)])\s+(.*)$/;
  const RE_REGUA = /^\s*(?:-{3,}|\*{3,}|_{3,})\s*$/;
  const RE_ALINHA = /^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$/;

  function celulas(linha) {
    return linha.trim().replace(/^\|/, '').replace(/(?<!\\)\|$/, '')
      .split(/(?<!\\)\|/).map((c) => c.trim());
  }

  function ehTabela(linhas, i) {
    return linhas[i].includes('|') && i + 1 < linhas.length &&
      linhas[i + 1].includes('-') && linhas[i + 1].includes('|') && RE_ALINHA.test(linhas[i + 1]);
  }

  function iniciaBloco(linhas, i) {
    const l = linhas[i];
    return !l.trim() || RE_TITULO.test(l) || RE_ITEM.test(l) || RE_REGUA.test(l) ||
      /^\s*>/.test(l) || ehTabela(linhas, i);
  }

  function markdown(fonte) {
    const linhas = fonte.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n').split('\n');
    const saida = document.createDocumentFragment();
    let i = 0;
    while (i < linhas.length) {
      const l = linhas[i];
      let m;
      if (!l.trim()) { i++; continue; }

      if ((m = RE_TITULO.exec(l))) {
        saida.append(el('h' + m[1].length, null, emLinha(m[2].trim())));
        i++;
      } else if (RE_REGUA.test(l)) {
        saida.append(el('hr'));
        i++;
      } else if (/^\s*>/.test(l)) {
        const dentro = [];
        while (i < linhas.length && /^\s*>/.test(linhas[i])) dentro.push(linhas[i++].replace(/^\s*>\s?/, ''));
        saida.append(el('blockquote', null, markdown(dentro.join('\n'))));
      } else if (ehTabela(linhas, i)) {
        const topo = celulas(l);
        const alinha = celulas(linhas[i + 1]).map((c) =>
          c.startsWith(':') && c.endsWith(':') ? 'center' : c.endsWith(':') ? 'right' : '');
        const celula = (tag, texto, col, escopo) => {
          const no = el(tag, { scope: escopo }, emLinha(texto));
          if (alinha[col]) no.style.textAlign = alinha[col];
          return no;
        };
        const corpo = el('tbody');
        i += 2;
        while (i < linhas.length && linhas[i].trim() && linhas[i].includes('|')) {
          const c = celulas(linhas[i++]);
          corpo.append(el('tr', null, ...topo.map((_, col) => celula('td', c[col] || '', col))));
        }
        const cabeca = el('thead', null, el('tr', null, ...topo.map((t, col) =>
          t ? celula('th', t, col, 'col') : celula('td', '', col))));
        saida.append(el('div', { class: 'tabela' }, el('table', null, cabeca, corpo)));
      } else if ((m = RE_ITEM.exec(l))) {
        const ordenada = m[2] !== undefined;
        const lista = el(ordenada ? 'ol' : 'ul', { start: ordenada && m[2] !== '1' ? m[2] : null });
        const itens = [];
        while (i < linhas.length) {
          const item = RE_ITEM.exec(linhas[i]);
          if (item && (item[2] !== undefined) === ordenada) {
            itens.push(item[3]);
            i++;
          } else if (!item && /^\s+\S/.test(linhas[i])) {
            itens[itens.length - 1] += ' ' + linhas[i++].trim();
          } else if (!linhas[i].trim() && i + 1 < linhas.length && RE_ITEM.test(linhas[i + 1]) &&
                     (RE_ITEM.exec(linhas[i + 1])[2] !== undefined) === ordenada) {
            i++;
          } else break;
        }
        itens.forEach((t) => lista.append(el('li', null, emLinha(t))));
        saida.append(lista);
      } else {
        const p = el('p');
        do {
          const atual = linhas[i++];
          const quebra = /( {2,}|\\)$/.test(atual);
          p.append(emLinha(atual.trim().replace(/\\$/, '')));
          if (i < linhas.length && !iniciaBloco(linhas, i)) p.append(quebra ? el('br') : ' ');
        } while (i < linhas.length && !iniciaBloco(linhas, i));
        saida.append(p);
      }
    }
    return saida;
  }

  /* ---------- roteiro ---------- */
  const VOZES = { 'NARRADOR': 'Dora', 'EMMA': 'Emma', 'MARK': 'Mark', 'OLIVER': 'Oliver' };
  const PAISES = { 'pt-BR': 'português', 'en-US': 'EUA', 'en-GB': 'Reino Unido' };

  function roteiro(fonte) {
    const saida = document.createDocumentFragment();
    for (const bruta of fonte.replace(/^\uFEFF/, '').split(/\r?\n/)) {
      const linha = bruta.trim();
      let m;
      if (!linha) continue;
      if ((m = RE_TITULO.exec(linha))) {
        // o título "#" já está no cabeçalho da aula
        if (m[1].length > 1) saida.append(el('h2', null, m[2]));
      } else if ((m = /^\[PAUSA\s+(\d+)\s*s\]$/i.exec(linha))) {
        saida.append(el('p', { class: 'pausa' }, 'pausa de ' + m[1] + ' s'));
      } else if ((m = /^\[([^\]|]+)\|([A-Za-z]{2}-[A-Za-z]{2})\]\s*(\[LENTO\]\s*)?(.*)$/.exec(linha))) {
        const [, voz, idioma, lento, texto] = m;
        const ingles = idioma.startsWith('en');
        saida.append(el('div', { class: 'fala voz-' + semAcento(voz) + (ingles ? ' en ' + idioma.toLowerCase() : ' pt') },
          el('p', { class: 'quem' },
            el('b', null, VOZES[voz] || voz),
            el('span', null, PAISES[idioma] || idioma),
            lento ? el('span', { class: 'selo' }, 'devagar') : null),
          el('p', { class: 'texto', lang: idioma }, texto)));
      } else {
        saida.append(el('p', null, linha));
      }
    }
    return saida;
  }

  /* ---------- estado ---------- */
  let dados = null;
  let base = 'audios/';
  let bases = ['audios/'];
  let fonteIdx = 0;
  let emPastas = true;       // false: a hospedagem guarda os mp3 todos juntos, sem a pasta do módulo
  const porNumero = new Map();
  const concluidas = new Set(guarda.ler('concluidas', []));
  let atual = null;          // aula aberta na tela
  let faseFiltro = 0;
  let aba = guarda.ler('aba', 'resumo') === 'roteiro' ? 'roteiro' : 'resumo';
  let rolagemLista = 0;
  const abertos = new Set();  // módulos expandidos
  const cacheTextos = new Map();

  const tres = (n) => String(n).padStart(3, '0');
  const disponivel = (a) => Boolean(a.temApoio || a.temRoteiro);
  const semAcento = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const posicao = (n) => Number(guarda.ler('pos:' + n, 0)) || 0;

  /* "Tema: detalhes" vira título curto + complemento */
  function partes(titulo) {
    const i = titulo.indexOf(': ');
    const tema = titulo.slice(0, i);
    if (i < 1 || tema.split('(').length !== tema.split(')').length) return [titulo, ''];
    const resto = titulo.slice(i + 2);
    return [tema, resto.charAt(0).toUpperCase() + resto.slice(1)];
  }

  function marcarConcluida(n, valor) {
    if (valor) concluidas.add(n); else concluidas.delete(n);
    guarda.gravar('concluidas', [...concluidas]);
    atualizarConcluir();
    if (!$('vista-lista').hidden) desenharLista();
  }

  /* ---------- mapa do curso ---------- */
  function desenharMapa(ultima) {
    const linhas = dados.fases.map((fase) => {
      const estacoes = dados.modulos.filter((m) => m.fase === fase.id).map((mod) => {
        const aulas = dados.aulas.filter((a) => a.modulo === mod.id);
        const feitas = aulas.filter((a) => concluidas.has(a.n)).length;
        const paradas = el('span', { class: 'paradas', 'aria-hidden': 'true' }, ...aulas.map((a) => el('i', {
          class: concluidas.has(a.n) ? 'feita' : ultima && ultima.n === a.n ? 'aqui' : disponivel(a) ? 'pronta' : null
        })));
        const botao = el('button', {
          type: 'button', class: 'estacao', title: mod.titulo,
          'aria-label': 'Módulo ' + mod.id + ': ' + mod.titulo + '. ' + feitas + ' de ' + aulas.length + ' aulas concluídas'
        }, paradas, el('span', null, mod.id + '. ' + mod.titulo));
        botao.addEventListener('click', () => irAoModulo(mod.id));
        return botao;
      });
      return el('div', { class: 'trilho', 'data-fase-cor': fase.id },
        el('h2', null, fase.nome, el('small', null, 'aulas ' + fase.de + ' a ' + fase.ate + ', ' + fase.nivel)),
        el('div', { class: 'estacoes' }, ...estacoes));
    });
    $('mapa').replaceChildren(...linhas);
  }

  function irAoModulo(id) {
    $('busca').value = '';
    $('so-disponiveis').checked = false;
    $('filtro-modulo').value = '0';
    abertos.add(id);
    escolherFase(0);
    const alvo = $('modulo-' + id);
    if (alvo) {
      const calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      alvo.scrollIntoView({ behavior: calmo ? 'auto' : 'smooth' });
      alvo.querySelector('summary').focus({ preventScroll: true });
    }
  }

  /* ---------- lista ---------- */
  function preencherModulos() {
    const sel = $('filtro-modulo');
    const antes = sel.value;
    sel.replaceChildren(el('option', { value: '0' }, 'Todos os módulos'),
      ...dados.modulos.filter((m) => !faseFiltro || m.fase === faseFiltro)
        .map((m) => el('option', { value: m.id }, 'Módulo ' + m.id + ': ' + m.titulo)));
    sel.value = [...sel.options].some((o) => o.value === antes) ? antes : '0';
  }

  function filtradas() {
    const busca = semAcento($('busca').value.trim());
    const numero = /^(?:aula\s*)?0*(\d{1,3})$/.exec(busca);
    const modulo = Number($('filtro-modulo').value);
    const so = $('so-disponiveis').checked;
    return dados.aulas.filter((a) =>
      (!faseFiltro || a.fase === faseFiltro) &&
      (!modulo || a.modulo === modulo) &&
      (!so || disponivel(a)) &&
      (!busca || (numero ? String(a.n).startsWith(numero[1]) : semAcento(a.titulo).includes(busca))));
  }

  function linhaAula(a) {
    const feita = concluidas.has(a.n);
    const andamento = !feita && posicao(a.n) > 5;
    const info = el('span', { class: 'linha-info' });
    if (a.minutos) info.append(el('span', null, a.minutos + ' min'));
    if (feita) info.append(el('span', { class: 'estado-concluida' }, '✓ Concluída'));
    else if (andamento) info.append(el('span', { class: 'estado-andamento' }, 'Em andamento'));
    if (!disponivel(a)) info.append(el('span', null, 'Em breve'));
    return el('li', null,
      el('a', { class: 'linha' + (feita ? ' concluida' : ''), href: '#aula-' + tres(a.n) },
        el('span', { class: 'placa' }, tres(a.n)),
        el('span', null,
          el('span', { class: 'linha-titulo' }, partes(a.titulo)[0]),
          partes(a.titulo)[1] ? el('span', { class: 'linha-detalhe' }, partes(a.titulo)[1]) : null,
          info)));
  }

  function desenharLista() {
    const aulas = filtradas();
    const filtrando = Boolean($('busca').value.trim() || Number($('filtro-modulo').value) || $('so-disponiveis').checked);
    const raiz = document.createDocumentFragment();

    for (const fase of dados.fases) {
      const daFase = aulas.filter((a) => a.fase === fase.id);
      if (!daFase.length) continue;
      const secao = el('section', { class: 'fase', 'data-fase-cor': fase.id },
        el('h2', null, fase.nome, el('small', null, fase.nivel)));
      for (const mod of dados.modulos.filter((m) => m.fase === fase.id)) {
        const doModulo = daFase.filter((a) => a.modulo === mod.id);
        if (!doModulo.length) continue;
        const total = dados.aulas.filter((a) => a.modulo === mod.id);
        const feitas = total.filter((a) => concluidas.has(a.n)).length;
        const ol = el('ol');
        const det = el('details', { class: 'modulo', id: 'modulo-' + mod.id },
          el('summary', null, el('div', null,
            el('h3', null, mod.titulo),
            el('small', null, 'Módulo ' + mod.id + ', aulas ' + mod.de + ' a ' + mod.ate +
              (feitas ? ' (' + feitas + (feitas === 1 ? ' concluída)' : ' concluídas)') : '')),
            feitas ? el('span', { class: 'modulo-prog', 'aria-hidden': 'true' },
              el('i', { style: '--pct:' + Math.round((feitas / total.length) * 100) + '%' })) : null)),
          ol);
        const preencher = () => { if (!ol.childElementCount) ol.append(...doModulo.map(linhaAula)); };
        if (filtrando || abertos.has(mod.id)) { det.open = true; }
        preencher();
        det.addEventListener('toggle', () => {
          if (filtrando) return;
          if (det.open) abertos.add(mod.id); else abertos.delete(mod.id);
        });
        secao.append(det);
      }
      raiz.append(secao);
    }

    if (!aulas.length) {
      const limpar = el('button', { type: 'button', class: 'botao' }, 'Limpar filtros');
      limpar.addEventListener('click', () => {
        $('busca').value = '';
        $('so-disponiveis').checked = false;
        $('filtro-modulo').value = '0';
        escolherFase(0);
      });
      raiz.append(el('div', { class: 'vazio estado' },
        el('strong', null, 'Nenhuma aula encontrada'),
        el('p', null, 'Mude a busca ou os filtros.'),
        limpar));
    }

    $('lista-aulas').replaceChildren(raiz);
    $('resultado').textContent = aulas.length + (aulas.length === 1 ? ' aula' : ' aulas') + ' na lista';

    const feitas = dados.aulas.filter((a) => concluidas.has(a.n)).length;
    $('progresso-texto').textContent = feitas + ' de ' + dados.aulas.length + ' concluídas';
    $('progresso-barra').max = dados.aulas.length;
    $('progresso-barra').value = feitas;

    const ultima = porNumero.get(guarda.ler('ultima', 0));
    const alvo = ultima || porNumero.get(1);
    const cont = $('continuar');
    cont.hidden = !alvo;
    if (alvo) {
      cont.href = '#aula-' + tres(alvo.n);
      cont.replaceChildren(el('small', null, ultima ? 'Continuar na aula ' + alvo.n : 'Começar pela aula 1'),
        el('strong', null, partes(alvo.titulo)[0]));
    }
    desenharMapa(ultima);
  }

  function escolherFase(id) {
    faseFiltro = id;
    document.querySelectorAll('.ficha').forEach((b) =>
      b.setAttribute('aria-pressed', String(Number(b.dataset.fase) === id)));
    preencherModulos();
    desenharLista();
  }

  /* ---------- aula ---------- */
  function estadoVazio(titulo, texto, repetir) {
    const caixa = el('div', { class: 'estado' }, el('strong', null, titulo), el('p', null, texto));
    if (repetir) {
      const b = el('button', { type: 'button', class: 'botao' }, 'Tentar de novo');
      b.addEventListener('click', repetir);
      caixa.append(b);
    }
    return caixa;
  }

  async function carregarTexto(aula, destino, caminho, existe, desenhar) {
    const vazio = () => estadoVazio('Esta aula ainda não foi publicada',
      'O material aparece aqui assim que ficar pronto. Enquanto isso, escolha outra aula.');
    const botaoImprimir = destino.id === 'folha' ? $('imprimir') : null;
    if (botaoImprimir) botaoImprimir.hidden = true;
    if (!existe) { destino.replaceChildren(vazio()); return; }

    destino.replaceChildren(el('p', { class: 'aviso', role: 'status' }, 'Carregando…'));
    let texto = cacheTextos.get(caminho);
    let semRede = false;
    if (texto === undefined) {
      try {
        const r = await fetch(caminho, { cache: 'no-cache' });
        if (r.ok) {
          texto = await r.text();
          cacheTextos.set(caminho, texto);
        } else semRede = r.status !== 404;
      } catch { semRede = true; }
    }
    if (atual !== aula) return;  // a pessoa já mudou de aula

    if (texto !== undefined) {
      destino.replaceChildren(desenhar(texto));
      if (botaoImprimir) botaoImprimir.hidden = false;
    } else if (semRede) {
      destino.replaceChildren(estadoVazio('Não deu para carregar', 'Confira a conexão e tente de novo.',
        () => carregarTexto(aula, destino, caminho, existe, desenhar)));
    } else destino.replaceChildren(vazio());
  }

  function atualizarConcluir() {
    if (!atual) return;
    const feita = concluidas.has(atual.n);
    $('concluir').setAttribute('aria-pressed', String(feita));
    $('concluir').textContent = feita ? 'Concluída' : 'Marcar como concluída';
  }

  function vizinha(id, n, rotulo) {
    const no = $(id);
    if (porNumero.has(n)) {
      no.href = '#aula-' + tres(n);
      no.setAttribute('aria-label', rotulo + ': aula ' + n);
    } else {
      no.removeAttribute('href');
      no.removeAttribute('aria-label');
    }
  }

  function escolherAba(nome, focar) {
    aba = nome;
    guarda.gravar('aba', nome);
    for (const k of ['resumo', 'roteiro']) {
      const b = $('aba-' + k);
      const sim = k === nome;
      b.setAttribute('aria-selected', String(sim));
      b.tabIndex = sim ? 0 : -1;
      $('painel-' + k).hidden = !sim;
      if (sim && focar) b.focus();
    }
  }

  function abrirAula(a) {
    atual = a;
    guarda.gravar('ultima', a.n);
    abertos.add(a.modulo);
    const fase = dados.fases.find((f) => f.id === a.fase);
    const mod = dados.modulos.find((m) => m.id === a.modulo);

    $('vista-aula').dataset.faseCor = a.fase;
    $('aula-placa').textContent = tres(a.n);
    const [tema, detalhe] = partes(a.titulo);
    $('aula-titulo').textContent = tema;
    $('aula-detalhe').textContent = detalhe;
    $('aula-detalhe').hidden = !detalhe;
    $('aula-meta').textContent = 'Fase ' + a.fase + ' (' + fase.nome + '), módulo ' + mod.id + ': ' +
      mod.titulo + (a.minutos ? '. ' + a.minutos + ' min' : '');
    document.title = 'Aula ' + a.n + ': ' + tema;
    vizinha('anterior', a.n - 1, 'Anterior');
    vizinha('proxima', a.n + 1, 'Próxima');
    atualizarConcluir();
    escolherAba(aba);
    carregarTexto(a, $('folha'), a.apoio, a.temApoio, markdown);
    carregarTexto(a, $('roteiro'), a.roteiro, a.temRoteiro, roteiro);

    // não interrompe o que está tocando
    if (audio.paused || !noPlayer) carregarAudio(a);
    else atualizarPlayer();
  }

  function rota(primeira) {
    if (location.hash === '#conteudo') { $('conteudo').focus(); return; }
    const m = /^#aula-(\d{1,3})$/.exec(location.hash);
    const a = m && porNumero.get(Number(m[1]));
    const naLista = !a;
    if (!$('vista-lista').hidden && !naLista) rolagemLista = window.scrollY;

    $('vista-lista').hidden = !naLista;
    $('vista-aula').hidden = naLista;
    document.body.classList.toggle('na-lista', naLista);

    if (a) {
      abrirAula(a);
      window.scrollTo(0, 0);
      if (!primeira) $('aula-titulo').focus({ preventScroll: true });
    } else {
      atual = null;
      document.title = 'Inglês Avançado para IT/OT: curso em áudio';
      desenharLista();
      window.scrollTo(0, rolagemLista);
      if (!primeira) $('titulo-lista').focus({ preventScroll: true });
      // sem áudio carregado não há o que mostrar na lista
      if (!noPlayer || !temSom || (audio.paused && !audio.currentTime)) $('player').hidden = true;
      else atualizarPlayer();
    }
  }

  /* ---------- player ---------- */
  const audio = $('audio');
  const VELOCIDADES = [0.85, 1, 1.25, 1.5];
  let velocidade = VELOCIDADES.includes(guarda.ler('velocidade', 1)) ? guarda.ler('velocidade', 1) : 1;
  let noPlayer = null;     // aula carregada no player
  let temSom = false;      // há um mp3 utilizável
  let retomar = 0;
  let ultimoSalvo = 0;
  let jaMarcou = false;
  let avisoPlayer = '';
  let quedas = 0;          // falhas seguidas ao carregar o áudio desta aula
  let falhou = false;      // desistiu de carregar sozinho; o botão de tocar tenta de novo
  let quisTocar = 0;       // hora do último pedido de tocar ou do último instante tocando

  const endereco = (a, idx = fonteIdx) => {
    const b = bases[idx] || base;
    return b + (emPastas && !b.startsWith('http') ? a.audio : a.audio.split('/').pop());
  };

  const relogio = (s) => {
    if (!Number.isFinite(s)) return '--:--';
    s = Math.max(0, Math.floor(s));
    const h = Math.floor(s / 3600);
    const min = Math.floor(s / 60) % 60;
    return (h ? h + ':' + String(min).padStart(2, '0') : min) + ':' + String(s % 60).padStart(2, '0');
  };

  function salvarPosicao() {
    if (!noPlayer || !temSom || audio.readyState < 1 || audio.ended) return;
    const t = Math.floor(audio.currentTime);
    if (t > 0) guarda.gravar('pos:' + noPlayer.n, t);
    ultimoSalvo = Date.now();
  }

  function carregarAudio(a) {
    if (noPlayer === a && temSom) { atualizarPlayer(); return; }
    salvarPosicao();
    noPlayer = a;
    temSom = Boolean(a.temAudio);
    jaMarcou = false;
    avisoPlayer = '';
    quedas = 0;
    falhou = false;
    fonteIdx = 0;
    quisTocar = 0;
    retomar = posicao(a.n);
    audio.pause();
    if (temSom) {
      audio.src = endereco(a, fonteIdx);
      audio.defaultPlaybackRate = velocidade;
      audio.playbackRate = velocidade;
    } else if (audio.hasAttribute('src')) {
      audio.removeAttribute('src');
      audio.load();
    }
    metadados();
    atualizarPlayer();
  }

  function atualizarPlayer() {
    if (!noPlayer) return;
    const dock = $('player');
    dock.hidden = false;
    dock.classList.toggle('sem-audio', !temSom);

    const titulo = $('player-titulo');
    titulo.href = '#aula-' + tres(noPlayer.n);
    titulo.replaceChildren(el('span', null, noPlayer.n + '. ' + partes(noPlayer.titulo)[0]));

    const tocando = temSom && !audio.paused;
    const status = temSom ? avisoPlayer : 'Áudio em breve';
    if ($('player-status').textContent !== status) $('player-status').textContent = status;
    for (const id of ['velocidade', 'voltar15', 'tocar', 'avancar15', 'barra']) $(id).disabled = !temSom;
    $('tocar').classList.toggle('tocando', tocando);
    $('tocar').setAttribute('aria-label', tocando ? 'Pausar' : 'Tocar');
    const v = String(velocidade).replace('.', ',') + '×';
    $('velocidade').textContent = v;
    $('velocidade').setAttribute('aria-label', 'Velocidade ' + v + '. Tocar para mudar');
    $('ouvir-esta').hidden = !(atual && atual !== noPlayer && atual.temAudio);
    atualizarTempo();
  }

  function atualizarTempo() {
    const dur = temSom && Number.isFinite(audio.duration) ? audio.duration : NaN;
    const t = temSom ? (audio.readyState ? audio.currentTime : retomar) : 0;
    const barra = $('barra');
    barra.max = Number.isFinite(dur) ? Math.floor(dur) : 0;
    barra.value = Math.floor(t);
    barra.setAttribute('aria-valuetext', relogio(t) + ' de ' + relogio(dur));
    $('tempo-atual').textContent = relogio(t);
    $('tempo-total').textContent = relogio(dur);
  }

  /* Pede o arquivo de novo e volta ao ponto onde estava. Se houver mais de um servidor
     em config.json (audioBases), troca automaticamente para o próximo quando o atual falhar. */
  function recarregar(voltarATocar, tentarProximaFonte) {
    const t = audio.currentTime || retomar;
    if (t > 0) {
      retomar = t;
      guarda.gravar('pos:' + noPlayer.n, Math.floor(t));
    }
    if (tentarProximaFonte && bases.length > 1) {
      fonteIdx = (fonteIdx + 1) % bases.length;
      avisoPlayer = 'Trocando servidor…';
    } else {
      avisoPlayer = 'Reconectando…';
    }
    audio.src = endereco(noPlayer, fonteIdx);
    audio.defaultPlaybackRate = velocidade;
    audio.playbackRate = velocidade;
    if (voltarATocar) tocar();
    atualizarPlayer();
  }

  function tocar() {
    if (!temSom) return;
    quisTocar = Date.now();
    if (falhou) {
      falhou = false;
      quedas = 0;
      recarregar(true);
      return;
    }
    const p = audio.play();
    if (p) p.catch(() => atualizarPlayer());  // bloqueio de autoplay ou arquivo ausente
  }
  const alternar = () => (audio.paused || falhou ? tocar() : audio.pause());

  function irPara(t) {
    if (!temSom || !audio.readyState) return;
    const dur = Number.isFinite(audio.duration) ? audio.duration : t;
    audio.currentTime = Math.min(Math.max(0, t), dur);
    atualizarTempo();
  }
  const pular = (s) => irPara(audio.currentTime + s);

  /* leva o player (e a tela, se ela mostra a aula do player) para outra aula */
  function trocarPara(n, comecar) {
    const destino = porNumero.get(n);
    if (!destino || !destino.temAudio) return;
    const seguirTela = atual && atual === noPlayer;
    salvarPosicao();
    audio.pause();
    carregarAudio(destino);
    if (comecar) tocar();
    if (seguirTela) location.hash = 'aula-' + tres(n);
  }

  function metadados() {
    if (!('mediaSession' in navigator) || !noPlayer) return;
    const mod = dados.modulos.find((m) => m.id === noPlayer.modulo);
    try {
      navigator.mediaSession.metadata = temSom ? new MediaMetadata({
        title: 'Aula ' + noPlayer.n + ': ' + partes(noPlayer.titulo)[0],
        artist: 'Inglês Avançado para IT/OT',
        album: 'Módulo ' + mod.id + ': ' + mod.titulo
      }) : null;
    } catch { /* navegador sem MediaMetadata */ }
  }

  function estadoSistema() {
    if (!('mediaSession' in navigator) || !temSom) return;
    navigator.mediaSession.playbackState = audio.paused ? 'paused' : 'playing';
    if (navigator.mediaSession.setPositionState && Number.isFinite(audio.duration)) {
      try {
        navigator.mediaSession.setPositionState({
          duration: audio.duration,
          playbackRate: audio.playbackRate,
          position: Math.min(audio.currentTime, audio.duration)
        });
      } catch { /* valores transitórios */ }
    }
  }

  function ligarControlesDoSistema() {
    if (!('mediaSession' in navigator)) return;
    const acoes = {
      play: tocar,
      pause: () => audio.pause(),
      seekbackward: (d) => pular(-(d.seekOffset || 15)),
      seekforward: (d) => pular(d.seekOffset || 15),
      seekto: (d) => irPara(d.seekTime),
      previoustrack: () => noPlayer && trocarPara(noPlayer.n - 1, true),
      nexttrack: () => noPlayer && trocarPara(noPlayer.n + 1, true)
    };
    for (const [nome, fn] of Object.entries(acoes)) {
      try { navigator.mediaSession.setActionHandler(nome, fn); } catch { /* ação não suportada */ }
    }
  }

  function ligarPlayer() {
    $('tocar').addEventListener('click', alternar);
    $('voltar15').addEventListener('click', () => pular(-15));
    $('avancar15').addEventListener('click', () => pular(15));
    $('barra').addEventListener('input', (e) => irPara(Number(e.target.value)));
    $('velocidade').addEventListener('click', () => {
      velocidade = VELOCIDADES[(VELOCIDADES.indexOf(velocidade) + 1) % VELOCIDADES.length];
      guarda.gravar('velocidade', velocidade);
      audio.defaultPlaybackRate = audio.playbackRate = velocidade;
      atualizarPlayer();
    });
    $('ouvir-esta').addEventListener('click', () => { audio.pause(); carregarAudio(atual); tocar(); });

    // após toque ou clique, o foco sai do botão para a barra de espaço voltar a tocar/pausar
    $('player').addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (b && e.detail > 0) b.blur();
    });

    audio.addEventListener('loadedmetadata', () => {
      audio.playbackRate = velocidade;
      if (retomar > 0 && retomar < audio.duration - 5) audio.currentTime = retomar;
      atualizarPlayer();
      estadoSistema();
    });
    audio.addEventListener('durationchange', atualizarTempo);
    audio.addEventListener('play', () => { if (!quedas) avisoPlayer = ''; atualizarPlayer(); estadoSistema(); });
    audio.addEventListener('pause', () => { salvarPosicao(); atualizarPlayer(); estadoSistema(); });
    audio.addEventListener('seeked', () => { salvarPosicao(); estadoSistema(); });
    audio.addEventListener('ratechange', estadoSistema);
    audio.addEventListener('waiting', () => { if (audio.paused) return; avisoPlayer = 'Carregando…'; atualizarPlayer(); });
    for (const ev of ['playing', 'canplay', 'seeked', 'pause']) {
      audio.addEventListener(ev, () => {
        if (avisoPlayer === 'Carregando…' || (avisoPlayer === 'Reconectando…' && ev !== 'pause')) {
          avisoPlayer = '';
          atualizarPlayer();
        }
      });
    }
    audio.addEventListener('timeupdate', () => {
      atualizarTempo();
      if (!noPlayer || audio.paused) return;
      quisTocar = Date.now();
      if (quedas && audio.currentTime > retomar + 5) quedas = 0;   // voltou a tocar de verdade
      if (Date.now() - ultimoSalvo > 4000) salvarPosicao();
      if (!jaMarcou && audio.duration && audio.currentTime >= audio.duration * 0.95) {
        jaMarcou = true;
        if (!concluidas.has(noPlayer.n)) marcarConcluida(noPlayer.n, true);
      }
    });
    audio.addEventListener('ended', () => {
      guarda.apagar('pos:' + noPlayer.n);
      retomar = 0;
      if (!concluidas.has(noPlayer.n)) marcarConcluida(noPlayer.n, true);
      const prox = porNumero.get(noPlayer.n + 1);
      if (prox && prox.temAudio) {
        trocarPara(prox.n, true);
      } else {
        avisoPlayer = prox ? 'Próxima aula em breve' : 'Curso concluído';
        atualizarPlayer();
      }
    });
    audio.addEventListener('error', () => {
      if (!audio.hasAttribute('src') || !noPlayer) return;
      const voltarATocar = Date.now() - quisTocar < 20000;
      const maxTentativas = Math.max(2, bases.length);
      if (quedas < maxTentativas) {
        quedas += 1;
        recarregar(voltarATocar, bases.length > 1);
        return;
      }
      falhou = true;
      audio.pause();   // o Firefox não pausa sozinho depois do erro
      avisoPlayer = 'Não deu para carregar o áudio. Toque em tocar para tentar de novo.';
      atualizarPlayer();
    });

    window.addEventListener('pagehide', salvarPosicao);
    document.addEventListener('visibilitychange', () => { if (document.hidden) salvarPosicao(); });

    if (window.ResizeObserver) {
      new ResizeObserver(() => {
        const dock = $('player');
        document.documentElement.style.setProperty('--altura-player', dock.hidden ? '0px' : dock.offsetHeight + 'px');
      }).observe($('player'));
    }
    ligarControlesDoSistema();
  }

  /* ---------- eventos gerais ---------- */
  function ligarTela() {
    $('filtros').addEventListener('submit', (e) => { e.preventDefault(); $('busca').blur(); });
    $('busca').addEventListener('input', desenharLista);
    $('so-disponiveis').addEventListener('change', desenharLista);
    $('filtro-modulo').addEventListener('change', desenharLista);
    document.querySelectorAll('.ficha').forEach((b) =>
      b.addEventListener('click', () => escolherFase(Number(b.dataset.fase))));

    $('concluir').addEventListener('click', () => marcarConcluida(atual.n, !concluidas.has(atual.n)));
    $('imprimir').addEventListener('click', () => window.print());
    for (const nome of ['resumo', 'roteiro']) $('aba-' + nome).addEventListener('click', () => escolherAba(nome));

    $('zerar').addEventListener('click', () => {
      if (!window.confirm('Apagar as aulas concluídas, as posições do áudio e as preferências deste aparelho?')) return;
      audio.pause();
      noPlayer = null;   // impede que a posição seja gravada de novo
      temSom = false;
      audio.removeAttribute('src');
      audio.load();
      guarda.zerar();
      concluidas.clear();
      abertos.clear();
      abertos.add(1);
      velocidade = 1;
      $('player').hidden = true;
      if (atual) { atualizarConcluir(); carregarAudio(atual); }
      else desenharLista();
    });

    document.addEventListener('keydown', (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey || e.defaultPrevented) return;
      const alvo = e.target;
      if (alvo.getAttribute('role') === 'tab' && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) {
        e.preventDefault();
        escolherAba(aba === 'resumo' ? 'roteiro' : 'resumo', true);
        return;
      }
      if (alvo.isContentEditable || alvo.tagName === 'TEXTAREA' || alvo.tagName === 'SELECT' ||
          (alvo.tagName === 'INPUT' && alvo.type !== 'range')) return;
      if (!temSom || $('player').hidden) return;
      if (e.key === ' ') {
        if (alvo.closest('button, summary')) return;  // espaço aciona o próprio controle
        e.preventDefault();
        if (!e.repeat) alternar();
      } else if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        e.preventDefault();
        pular(e.key === 'ArrowLeft' ? -15 : 15);
      }
    });

    window.addEventListener('hashchange', () => rota(false));
  }

  /* ---------- início ---------- */
  async function json(caminho) {
    const r = await fetch(caminho, { cache: 'no-cache' });
    if (!r.ok) throw new Error(caminho + ': ' + r.status);
    return r.json();
  }

  async function iniciar() {
    $('carregando').replaceChildren('Carregando as aulas…');
    try {
      const [lista, config] = await Promise.all([json('aulas.json'), json('config.json').catch(() => ({}))]);
      dados = lista;
      if (Array.isArray(config.audioBases) && config.audioBases.length) {
        bases = config.audioBases.filter((u) => typeof u === 'string' && u.trim());
        base = bases[0] || base;
      } else if (typeof config.audioBase === 'string') {
        base = config.audioBase;
        bases = [base];
      }
      if (config.audioPastas === false) emPastas = false;
    } catch {
      const b = el('button', { type: 'button', class: 'botao' }, 'Tentar de novo');
      b.addEventListener('click', iniciar);
      $('carregando').replaceChildren('Não deu para carregar a lista de aulas. Confira a conexão. ', b);
      return;
    }
    dados.aulas.forEach((a) => porNumero.set(a.n, a));
    const ultima = porNumero.get(guarda.ler('ultima', 0));
    abertos.add(ultima ? ultima.modulo : 1);
    $('carregando').hidden = true;
    preencherModulos();
    ligarPlayer();
    ligarTela();
    rota(true);
  }

  iniciar();
})();
