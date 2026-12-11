# Plano: refazer TODAS as explicações de Matemática e Física (11/12/2026)

## Context
Pablo (10/12): refazer todas as explicações no molde do foguete (papel parado, exemplo parecido, "agora o seu",
resposta só no fim; regra 61 em Funções). Hoje fechei Funções (11 aulas). Ele pediu plano que previna problema,
economize token, orquestre e aprenda.

**Medido no banco agora (SQL, questões distintas, sem -ita-/-acima-, aula anterior a 10/12):**
- Matemática: **177** (54 já respondidas por ele, 28 com imagem)
- Física: **108** (22 respondidas, 16 com imagem)
- Total **285**. Meu "faltam 61" de antes estava ERRADO (vinha da anotação, não do banco).

**Custo medido hoje:** escritor ~90-120 mil por leva de 3; aluno-do-zero ~60-75 mil por leva de 3
→ ~60 mil por questão → 285 ≈ **17 milhões de tokens** se nada mudar. Precisa cortar.

## Pronto quando
1. SQL: 0 questões de Mat/Fís (fora -ita-/-acima-) com aula anterior a 10/12.
2. Todas com `conferir-amostra.cjs` = 0 achados e gabarito da aula = `respostaCorreta`.
3. Commit + push de cada leva; memória `refazer-explicacoes-de-matematica.md` com o número do SQL.

## Economia (o que muda)
1. **Script único de leva** `docs/nivel-acima/leva.sh N id=nome...` (novo, eu escrevo): exporta do banco,
   roda gerador, conferir, texto, separa cego/fim, converte e simula. Corta ~8 chamadas minhas por leva.
   Roda fora do isolamento (tsx precisa de pipe; banco precisa do .env) — já visto hoje.
2. **Leva de 6, não 3**, com o MESMO escritor continuado e o aluno NOVO a cada leva (continuado, em 11/12 repetiu o relatório velho) (continuar custou
   menos que abrir: 116 mil x 88 mil para o mesmo tamanho). Abrir agente novo a cada ~4 levas (contexto cheio).
3. **Aluno-do-zero só lê o cego + fim** (texto curto), e eu só reabro para trava GRAVE.
4. **Agrupar por conteúdo**: 6 questões do mesmo assunto por leva = escritor reaproveita exemplo e desenho.
5. Eu não leio html; só `tail -1` do conferir e a foto de 1 aula por leva.
6. Meta: ~35 mil por questão → ~10 milhões no total. Medir com `/usage` na 1ª e na 5ª leva (? a provar).

## Ordem (prioridade = o que ele estuda agora)
1. Matemática por conteúdo: Combinatória → Estatística → Equações → Aritmética → Grandezas → Geometria Plana
   → as soltas (Dia 2, ENEM parecidas, Revisão de erros, Cume).
2. Física por conteúdo: Cinemática → Dinâmica → Termo → Ondas → Óptica → Eletricidade.
3. Dentro de cada um: primeiro as **respondidas por ele** (76) — são as que ele já viu e pode reabrir.

## Fluxo de cada leva (quem faz)
| Passo | Quem | Prova |
|---|---|---|
| 1. SQL escolhe 6 ids do conteúdo | eu (neon, só leitura) | lista de ids |
| 2. Exportar lote | `leva.sh` | lote-N.json |
| 3. Escrever 6 aulas | `escritor` (continuado) | montar-leva-N.py |
| 4. Conferir tela + separar cego | `leva.sh` | "achados: 0" x6 |
| 5. Gabarito às cegas + travas | `aluno-do-zero` (continuado) | letras = gabarito |
| 6. Consertar grave | eu (até 5 linhas) ou escritor | conferir de novo |
| 7. Simular, gravar | `leva.sh` + `--gravar` | "Gravadas: 6", cópia em ~/backups-prepenem |
| 8. Commit + push a cada 2 levas | eu | hash |

## Problemas previstos e a trava
| Problema (visto hoje ou antes) | Trava |
|---|---|
| id errado (vendedor era "escada", não "banco") | ids saem do SQL, nunca de cabeça |
| aluno via a resposta junto | `leva.sh` sempre separa cego/fim |
| aluno dá alarme falso sobre desenho | já gravado no agente; eu confiro na foto |
| escritor grava nota em docs/nivel-acima/.claude | pedido diz "raiz do repo"; `leva.sh` acusa a pasta |
| questão com imagem (44): escritor não vê o gráfico | lote leva o link; aluno avisado; foto minha nessa aula |
| gabarito do banco errado | escritor avisa; eu paro aquela, gravo as outras, anoto em melhorias.md |
| questão respondida: alternativa não muda | o gravador já barra (`userProgress.count`) |
| limite 429 / contexto cheio | 2 agentes no máximo ao mesmo tempo; compactar antes de frente nova |
| regra nova do Pablo no meio | entra em padrao-aprovado.md + pedido-escritor-lote.md na hora; vale da leva seguinte |
| Física usa símbolo (ΔS, VM; regras 30-32) | pedido da leva de Física cita essas regras |

## Aprender (cada leva)
- Trava do aluno que repetiu em 2 levas → 1 linha em `pedido-escritor-lote.md` (lista "travas que mais repetiram").
- Erro do aluno → 1 linha no `aluno-do-zero.md`. Erro meu → memória.
- A cada 5 levas: contar tokens e travas por leva; se travas não caem, parar e repensar o pedido.

## Ritmo
- ~48 levas de 6. Por sessão: ~5 levas (30 aulas), depois commit, memória atualizada e `/compact`.
- Pablo não precisa aprovar cada uma (ele disse "usa o aluno do zero"); ele vê quando abrir a prova.

## Arquivos
- Novo: `docs/nivel-acima/leva.sh`
- Reusar: `scripts/_exportar-lote.mts`, `docs/nivel-acima/conferir-amostra.cjs`, `texto-amostra.cjs`,
  `scripts/amostra-para-lousa.mts`, `scripts/gravar-lousa-amostra.ts`, `pedido-escritor-lote.md`.
- Atualizar: memória `refazer-explicacoes-de-matematica.md` (número 285 e este plano).

## Verificação final
- SQL do "pronto quando" = 0.
- Foto de 1 aula por conteúdo no site (produção), com `reducedMotion: "reduce"`.
