# Lastro Consultoria Financeira

Site institucional, calculadora de dívidas, identidade visual e material comercial da Lastro, consultoria em gestão financeira para pequenas e médias empresas.

## O que há neste repositório

| Pasta | Conteúdo |
| --- | --- |
| raiz, `solucoes/`, `materiais/`, `assets/` | Site estático (HTML, CSS e JavaScript puro), gerado a partir de `fonte/` |
| `fonte/` | Gerador (`build.py`), textos (`conteudo.py`), painel de interessados da versão no Claude e verificador de links |
| `assets/calculadora.js` | Calculadora do custo das dívidas (roda no navegador; os dados não saem do computador do visitante) |
| `docs/` | Manual de marca e guia comercial (prospecção, scripts, objeções, precificação) |
| `marca/` | Logotipos em SVG |
| `planilha/` | Google Apps Script que grava os interessados numa planilha |
| `.github/workflows/` | Verificação e publicação automática no GitHub Pages |

## Publicar

1. Em **Settings → Pages**, escolha **Source: GitHub Actions**.
2. Endereço: `https://jejze4364.github.io/lastro-consultoria/`.
3. Domínio próprio: informe em **Custom domain** e atualize `BASE_URL` em `fonte/build.py`.

## Editar

```bash
python3 fonte/build.py . pages      # gera as páginas
python3 fonte/verificar_links.py .  # confere os links
```

Textos das soluções e materiais em `fonte/conteudo.py`; páginas em `fonte/build.py`.

**Dados cadastrais e equipe:** tudo em `fonte/dados.py` (CNPJ, endereço, telefone, WhatsApp, LinkedIn, encarregado de dados e a lista da equipe, com nome, cargo, registro, minibiografia e foto). Campos vazios não aparecem no site; a seção Equipe só aparece quando houver alguém cadastrado. O gerador avisa o que falta.

**Imagens:** ilustração do topo, ícones das soluções e monograma são desenhos próprios em SVG (`fonte/ilustracoes.py`). A capa de compartilhamento `assets/og.png` é gerada por `python3 fonte/capa.py` (requer Playwright). Fontes em `assets/fonts/` (SIL Open Font License).

## Banco de interessados

1. Crie uma planilha no Google Drive, abra **Extensões → Apps Script** e cole `planilha/apps-script.gs`.
2. **Implantar → App da Web**, executar como *Eu*, acesso *Qualquer pessoa*.
3. Cole a URL em `FORM_ENDPOINT`, no início de `assets/site.js`.

Sem isso, o formulário abre o e-mail do visitante com a mensagem pronta. A versão publicada no Claude grava no banco de dados do próprio Claude e tem o painel `interessados.html`.

## Separação da Quicoli Advocacia

A Lastro e a Quicoli Advocacia são empresas independentes. O Estatuto da Advocacia proíbe divulgar a advocacia junto com outra atividade: este site não menciona a Quicoli nem oferece serviços jurídicos, e o site da Quicoli não menciona a Lastro.
