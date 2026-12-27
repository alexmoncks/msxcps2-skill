# Motor de luta

Vale para qualquer elenco original. São técnicas que funcionaram num motor de luta nesse hardware; o código dele não acompanha esta
skill.

## Desenho
- Lutadores, projéteis, faíscas, sombras e barras são sprites do modo 3. A pose só é copiada para a folha de sprites quando muda.
- Pose de até 112 x 128 pontos e 15 cores; até 24 páginas de 16 KB por lutador. Se passar, corte quadros intermediários, não golpes.
- Arte feita para 384 x 224 encolhe para 256 x 212 com fatores 0,667 e 0,946.
- Paleta: 0 a 95 em seis jogos de 16 (placar, efeitos, lutador 1, projétil, lutador 2, brancos); 96 a 255 para o cenário.
- Confira a escala das folhas entre si: um lutador fora de proporção aparece logo. Compare com um retrato em tamanho certo.

## Regras de jogo já resolvidas
Golpes fracos e fortes, projétil, antiaéreo, giratório, Super com três níveis, comandos de direção, defesa em pé e abaixado, dano na
defesa, sequências com contador, relógio de 99, melhor de três, computador que joga, dois jogadores, joystick.

## Telas
- Seleção, mapa com o próximo adversário, "VS", vencedor com frase, escada de oito lutas, continuar em dez segundos.
- Conte sprites por linha e no total (64) antes de desenhar uma tela: a do vencedor perdeu a frase por passar do limite.

## Carga por fases
- Divida a VRAM em partes e carregue pedaços enquanto espera o retraço. Fixos: placar e efeitos comuns. O resto só enquanto serve.
- Carregue só os dois lutadores da luta e uma arena. Comece a próxima na tela do vencedor.
- Animação de arena por pedaços: ache as caixas que mudam e copie só elas na figura escondida.

## Compactação
- LZ por bytes em blocos de 4 KB, aberto em fatias de 128 bytes para caber no fim de um quadro (`scripts/lz.py`).
- Compacta 3648 KB em 1282 KB, mas abrir uma página leva umas três vezes o tempo de copiá-la. Deixe sem compactar o que tem hora certa.
- Compactar não reduz o tempo de carga: troca espaço por espera. Num Z80 mais rápido, a espera diminui.

## Código
- Banco 0 fixo e quase cheio: ponha as telas num banco próprio, com portas de chamada nos dois sentidos.
- Tabelas de animação em bancos à parte, lidas de 8 em 8 bytes com cópia guardada.
