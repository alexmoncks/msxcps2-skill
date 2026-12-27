# Desempenho

O quadro tem 16,7 ms, ou uns 59.700 ciclos a 3,58 MHz. Deixe folga: 14 ms no pior caso é confortável, 16,8 já perde quadros.

## Achar o gargalo
1. Meça do início do quadro até "pronto", com média **e pior caso**, separado por situação (com e sem o objeto grande).
2. Repita com `set cmdtiming broken`. Caiu muito: é o VDP. Quase igual: é o Z80.
3. Compare 98h com 88h. No emulador, com a mesma cena, as cópias em 88h demoraram mais (o fundo levou 5,6 ms contra 1,7). A causa não
   foi encontrada, e só o hardware real dirá qual vale; projete para o caso lento.

## Receitas, da que mais rendeu para a que menos
| Receita | Efeito no pátio |
|---|---|
| comandos prontos na ROM por posição da câmera (512 bytes cada) | sem trem, 12,8 para 10,3 ms em 98h |
| retângulos ótimos, HMMM onde não há furo | com trem, cerca de 14,5 para 12,2 ms em 98h |
| juntar o céu do horizonte à serra | menos uma camada transparente, sem perder profundidade |
| parte baixa da cidade sem buracos | vira cópia rápida |
| trem longe e trem perto alternados | nunca os dois custos juntos |
| faixas de chão mais largas em 88h | menos interrupções, cada uma com uns 11 acessos ao VDP |

Resultado: 13,7 ms no pior caso em 98h e 16,8 em 88h, já no limite. Para pôr lutadores em 88h, alivie uma camada.

## Orçamento aproximado
- Montar um comando na hora: 1.300 a 1.700 ciclos. Mandar um pronto da ROM: cerca de 500.
- Interrupção de faixa: uns 400 ciclos.
- Cópia no emulador, por ponto: HMMM 0,05 µs em 98h e 0,15 em 88h; LMMM cerca de 0,2.

## Hábitos
- O VDP desenha enquanto o Z80 pensa: mande primeiro uma cópia longa e calcule os objetos durante ela.
- Movimento conta quadros; se a cena pode atrasar, conte retraços, ou tudo fica em câmera lenta.
- Paleta anima quase de graça: luzes, água, fogo, fundo de golpe especial (12 cores em 28 passos bastaram).
- Dados em outro banco: guarde os últimos lidos. Trocar de banco a cada consulta custou quadros.
