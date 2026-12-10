// Calculadora do custo das dívidas — Lastro. Os dados ficam só no navegador.
{
  const CHAVE = 'lastro-calculadora-v1';
  const $ = (s) => document.querySelector(s);
  const corpo = $('#dividas tbody');
  const brl = (v) => (isFinite(v) ? v : 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 });
  const pct = (v, casas = 1) => (isFinite(v) ? v : 0).toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas }) + '%';
  const num = (t) => {
    const s = String(t || '').replace(/[^\d,.-]/g, '');
    if (!s) return 0;
    // aceita "1.234,56" e "1234.56"
    let n;
    if (s.includes(',')) n = Number(s.replace(/\./g, '').replace(',', '.'));
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(s)) n = Number(s.replace(/\./g, '')); // 850.000
    else n = Number(s);
    return isFinite(n) ? n : 0;
  };
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  const EXEMPLO = {
    fat: '400.000', ger: '60.000',
    dividas: [
      { nome: 'Capital de giro — Banco A', saldo: '850.000', taxa: '3,2', parcela: '42.000' },
      { nome: 'Cartão empresarial', saldo: '38.000', taxa: '8,5', parcela: '9.500' },
      { nome: 'Financiamento de máquina', saldo: '420.000', taxa: '1,4', parcela: '14.800' },
      { nome: 'Antecipação de recebíveis', saldo: '120.000', taxa: '2,6', parcela: '22.000' },
    ],
  };

  function linha(d = {}) {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td data-l="Credor"><input aria-label="Credor ou modalidade" class="c-nome" value="${esc(d.nome || '')}" placeholder="Ex.: Capital de giro"></td>
      <td data-l="Saldo (R$)"><input aria-label="Saldo" class="c-saldo" inputmode="decimal" value="${esc(d.saldo || '')}" placeholder="0"></td>
      <td data-l="Taxa (% a.m.)"><input aria-label="Taxa mensal" class="c-taxa" inputmode="decimal" value="${esc(d.taxa || '')}" placeholder="0,0"></td>
      <td data-l="Parcela (R$)"><input aria-label="Parcela mensal" class="c-parcela" inputmode="decimal" value="${esc(d.parcela || '')}" placeholder="0"></td>
      <td><button type="button" class="remover" aria-label="Remover dívida">×</button></td>`;
    corpo.appendChild(tr);
  }

  function ler() {
    return {
      fat: $('#fat').value, ger: $('#ger').value,
      dividas: [...corpo.rows].map((tr) => ({
        nome: tr.querySelector('.c-nome').value, saldo: tr.querySelector('.c-saldo').value,
        taxa: tr.querySelector('.c-taxa').value, parcela: tr.querySelector('.c-parcela').value,
      })),
    };
  }

  function salvar() { try { localStorage.setItem(CHAVE, JSON.stringify(ler())); } catch (e) { /* sem armazenamento */ } }

  function carregar(dados) {
    $('#fat').value = dados.fat || '';
    $('#ger').value = dados.ger || '';
    corpo.innerHTML = '';
    (dados.dividas && dados.dividas.length ? dados.dividas : [{}, {}]).forEach(linha);
    calcular();
  }

  function calcular() {
    const dados = ler();
    const fat = num(dados.fat), ger = num(dados.ger);
    const ds = dados.dividas.map((d) => ({ nome: d.nome.trim() || 'Dívida sem nome', saldo: num(d.saldo), taxa: num(d.taxa), parcela: num(d.parcela) }))
      .filter((d) => d.saldo > 0 || d.parcela > 0);
    const total = ds.reduce((s, d) => s + d.saldo, 0);
    const parc = ds.reduce((s, d) => s + d.parcela, 0);
    const juros = ds.reduce((s, d) => s + d.saldo * d.taxa / 100, 0);
    const taxaMedia = total > 0 ? ds.reduce((s, d) => s + d.saldo * d.taxa, 0) / total : 0;
    const anual = (Math.pow(1 + taxaMedia / 100, 12) - 1) * 100;

    $('#r-total').textContent = brl(total);
    $('#r-parc').textContent = brl(parc);
    $('#r-taxa').textContent = pct(taxaMedia, 2) + ' a.m.';
    $('#r-taxa-a').textContent = pct(anual) + ' ao ano, equivalente';
    $('#r-juros').textContent = brl(juros);

    const comp = fat > 0 ? parc / fat * 100 : NaN;
    const barra = $('#r-barra');
    if (isFinite(comp)) {
      $('#r-comp').textContent = pct(comp);
      barra.style.width = Math.min(comp, 100) + '%';
      const nivel = comp < 10 ? ['ok', 'Faixa confortável.'] : comp < 15 ? ['atencao', 'Atenção: a dívida começa a disputar espaço com a operação.'] : ['alerta', 'Alerta: comprometimento alto. Vale revisar prazos e custos.'];
      barra.className = nivel[0];
      $('#r-comp-txt').textContent = nivel[1];
    } else {
      $('#r-comp').textContent = '—'; barra.style.width = '0%'; $('#r-comp-txt').textContent = 'Informe o faturamento mensal.';
    }

    const folga = $('#r-folga');
    if (ger > 0) {
      const f = ger - parc;
      folga.textContent = brl(f);
      folga.className = f < 0 ? 'neg' : '';
    } else { folga.textContent = '—'; folga.className = ''; }

    const ordem = ds.filter((d) => d.saldo > 0).sort((a, b) => b.taxa - a.taxa);
    $('#prior').innerHTML = ordem.length
      ? ordem.map((d) => `<li><strong>${esc(d.nome)}</strong> <span class="sub">— ${pct(d.taxa, 2)} a.m. (${pct((Math.pow(1 + d.taxa / 100, 12) - 1) * 100)} ao ano) · saldo ${brl(d.saldo)} · juros de ${brl(d.saldo * d.taxa / 100)} por mês</span></li>`).join('')
      : '<li class="sub">Preencha ao menos uma dívida com saldo e taxa.</li>';
    salvar();
  }

  document.addEventListener('input', (e) => { if (e.target.closest('.calc')) calcular(); });
  corpo.addEventListener('click', (e) => { if (e.target.classList.contains('remover')) { e.target.closest('tr').remove(); calcular(); } });
  $('#add').addEventListener('click', () => { linha(); corpo.lastElementChild.querySelector('input').focus(); });
  $('#exemplo').addEventListener('click', () => carregar(EXEMPLO));
  $('#limpar').addEventListener('click', () => carregar({}));

  let salvo = null;
  try { salvo = JSON.parse(localStorage.getItem(CHAVE) || 'null'); } catch (e) { salvo = null; }
  carregar(salvo || {});
}
