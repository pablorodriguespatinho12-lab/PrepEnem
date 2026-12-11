# Relatório da varredura de regras (10/12/2026)

**59 achados** (30 do projeto, 29 do global e memória): **48 consertados**, **5 esperam o comando das
travas**, **6 ficaram**.

## O bom e o ruim
- Bom: os arquivos principais estão dentro dos limites da documentação (87 e 117 linhas; teto 200);
  os testes das questões passam (173); o perfil do aluno cego já tinha sido arrumado.
- Ruim: travas que não barravam o que o texto prometia; regras novas empilhadas sem marcar a velha como
  vencida; uma skill que mandava esvaziar o arquivo com os cabeçalhos de segurança.

## Esperam o comando (`scripts/claude-config/aplicar-travas-1012.py`, 13 de 13 casos certos numa cópia)
Travas de envio ao GitHub, de arquivo de senhas e do banco; aprovação gravada quando o teste estoura o
tempo; envio barrado quando vem junto do commit.

## Ficaram
(a `decisoes-prepenem` foi dividida no mesmo dia: 699 para 316 linhas); teste do plugin caveman sem medida;
configuração de compactação não conferida; README velho dos ganchos globais; teto das lições em linhas;
descrição antiga da trava de ramo numa memória. A lista de permissões (`settings.json`) não foi tocada.

## Escolhas minhas na dúvida (dá para voltar atrás)
Celular: vale "só computador por enquanto". Papel parado: vale para explicação NOVA de questão. Teto de
quadros: 18.

## Travas que ficam
`scripts/claude-config/fiscal.py`, ligado em todos os chats por `instalar-fiscal.py` (9 de 9 casos com
defeito plantado; leva 1,3 s) e `node docs/nivel-acima/conferir-registro.cjs`.

Não pedi segunda opinião externa nem rodei o aluno cego com defeito plantado, para economizar.
Cópia de antes: `~/backups-prepenem/instrucoes-antes-2026-12-10.tgz`.
