# Testes e armadilhas

## Método
`testar.py`, no modelo, roda a ROM no openMSX, congela a cena, captura a tela e compara cada ponto com uma imagem montada a partir dos
planos. Rode em: 98h a 3,58, 5,37 e 7,16 MHz; 88h num MSX2+; R800 nas duas portas.

Aceito como limite físico: R800 em 98h, algumas centenas de pontos errados nas emendas do chão.

## Para a comparação ser honesta
- Recuse tela sem imagem. Já houve "0 pontos diferentes" com a tela e o modelo pretos.
- `throttle on` um instante antes da foto. Sem limite de velocidade o emulador pula quadros e a captura sai atrasada.
- `gamma 1`, sem brilho, contraste, ruído ou linhas, ou as cores não batem.
- Ao gravar vídeo, confira que a ROM filmada é a atual. É fácil gravar a anterior por engano.
- Separe os números por situação: a média esconde o quadro que atrasa.

## openMSX
- `SDL_AUDIODRIVER=dummy`, `LIBGL_ALWAYS_SOFTWARE=1` e `xvfb-run -a` numa máquina sem tela.
- `OPENMSX_SYSTEM_DATA` aponta para a pasta `share` do emulador que entende o V9968.
- `videosource V9968` mostra o cartucho em 88h. `z80_freq_locked off` e `z80_freq` mudam a velocidade.
- Acima de 8 MB, confira se a sua versão do openMSX lê a ROM ASCII16-X inteira.

## z80asm
- Nomes que começam com `A_`, `L_`, `m_` e parecidos podem ser lidos como registradores, sem aviso: `LD (HL),L_DIGIT & 255` virou
  `LD (HL),L`. Use outro prefixo e confira os bytes quando algo escrever no lugar errado.
- `EQU` usado antes de definido vale 0. `JR` tem alcance curto. Rótulos repetidos entre arquivos incluídos colidem.

## Python
- `uint8` estoura calado: `paleta * 255 / 31` dá cor errada. Converta para `float` antes. Aconteceu três vezes.

## Entrega
Guia com instalação, tamanhos de cada imagem e o que não apagar; erros do montador em português, dizendo o tamanho esperado. Siga o
próprio guia numa pasta vazia antes de enviar.
