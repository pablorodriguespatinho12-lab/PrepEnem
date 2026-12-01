# Plano: conferir as explicações confusas (30/11/2026)

Pedido do Pablo: "analise todas" e todo plano baseado em pesquisa de Stanford e GitHub.
Ponto de partida medido: 392 questões com algum alerta (887 "número sem origem", 116 passo comprido).
Aviso: `docs/plano-final-lousa.md` já registrou que a maioria dos "número sem origem" era alarme falso.

## Base

| Fonte | O que mostra | Como uso aqui |
|---|---|---|
| Bridge, Stanford, NAACL 2024 ([artigo](https://arxiv.org/abs/2310.10648), [código](https://github.com/rosewang2008/bridge)) | Decidir antes de escrever (erro, estratégia, intenção): respostas do GPT-4 76% mais preferidas | Cada reescrita começa com: onde trava, estratégia, intenção. (?) o estudo é de correção de erro em tutoria; levar para explicação escrita é inferência minha |
| Tutor CoPilot, Stanford, ensaio sorteado ([artigo](https://arxiv.org/pdf/2410.03017v2)) | +4 pontos de domínio; tutores fizeram mais perguntas que guiam | (?) onde couber, o passo pergunta antes de responder |
| anthropics/claude-cookbooks, GitHub, MIT ([padrões](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents)) | Um orquestra, outros executam, um avaliador devolve | `escritor` reescreve, `aluno-do-zero` avalia, `revisor-de-fatos` confere conta |

## Passos

1. Calibrar: 40 das 392, de matérias variadas. Medir quantos alertas são reais.
2. Consertar o medidor com os falsos achados e recontar.
3. Ler todas as 392 em lotes de 20 (2 a 3 agentes por vez), inclusive as de alerta que parecer falso.
4. Reescrever só as reais. Avaliador lê todas as reescritas, no máximo 2 rodadas.
5. Testes, gravar, publicar uma vez por matéria. Informar "conferi X de 392".

Custo em limite: não medido. Medir com `/usage` antes e depois do passo 1.
