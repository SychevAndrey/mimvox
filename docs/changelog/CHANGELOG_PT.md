# Registro de alterações

## 0.10.1

* **Remover o ruído de fundo de um take gravado:** um take salvo tem um seletor **Original | Sem ruído** ao lado de
  **Ouvir**. **Sem ruído** usa uma cópia sem o ruído de fundo no treinamento, no clipe de referência e em Falar;
  **Original** traz de volta a gravação sem alterações. O ruído é removido enquanto você grava (DPDFNet2, da Ceva,
  baseado no DeepFilterNet, um modelo de 10 MB que roda no processador), então a cópia já está pronta quando você para,
  mesmo em um computador sem placa de vídeo. Trocar enquanto o take toca continua do mesmo ponto, o que facilita
  comparar os dois. O componente opcional **Remoção de ruído melhor**, em Configurações > Módulos, gera cópias mais
  limpas (Inworld Voice Isolator), feitas na primeira vez que você clica em **Sem ruído**. Esta versão precisa de uma
  atualização da instalação.
  No macOS 13 só funciona a **Remoção de ruído melhor**, pois o DPDFNet2 precisa do macOS 14.
* **A fala gerada é marcada como feita por IA:** toda voz que Falar, Livro, Editar e Design geram (também pela API e
  pelo MCP) leva uma marca d'água inaudível (o Perth, da Resemble AI), e os arquivos dela, uma etiqueta "AI-generated
  with Mimvox", mantida nas exportações e nos vídeos.
* **O treinamento não é mais parado por falta de memória quando há memória de sobra:** no Linux, uma pausa curta, como a
  de um treinamento salvando o progresso, contava como falta de memória mesmo com a maior parte da RAM livre. Agora o
  Mimvox só para um modelo quando o computador também precisa ler memória de volta do disco.
* **O OmniVoice consegue usar uma voz nova em placas como a GTX 1650:** a verificação de um novo clipe de referência
  falhava nelas, porque os pesos de meia precisão do Whisper dão resultados inválidos nessas placas. Agora o Whisper
  roda de novo em precisão total e continua assim pelo resto da sessão.
* **O MCP lista os modelos:** a nova ferramenta `list_models` informa cada modelo de clonagem de voz instalado, com os
  idiomas dele e as marcas de fala que ele usa. As ferramentas de livro e de Falar de novo dizem que as marcas funcionam
  ali também, e agora as ferramentas chamam o Redub de Editar (Edit), como o aplicativo.
* **Trocar o idioma do aplicativo muda todos os textos de uma vez:** os cards de gravação são carregados de novo no novo
  idioma, as linhas de erro antigas somem, e as etapas da instalação mostram os nomes no novo idioma.
* **Auto voltou à lista de modelos de Falar em ucraniano:** com o HolosTTS instalado, a lista mostrava o HolosTTS, mas
  não o Auto.
* **Os textos ficam longe das bordas:** uma parte da gravação com título de duas linhas tem espaço acima e abaixo, e o
  botão de exportação no card Resultados de Falar fica dentro do card em todos os idiomas.

## 0.10.0

* **O aplicativo em 15 idiomas:** um botão com uma bandeira na barra superior escolhe o idioma: inglês, ucraniano,
  russo, alemão, francês, espanhol, italiano, japonês, chinês simplificado, português do Brasil, coreano, hindi, turco,
  polonês e indonésio. Na primeira vez que é aberto, o aplicativo usa o idioma do sistema. Todas as telas seguem esse
  idioma: a instalação, Voz, Falar, Livro, Editar, Design, Configurações, o player, as atualizações, as caixas de
  diálogo de arquivos, as mensagens de erro e as próprias mensagens do motor de fala (erros, etapas da instalação,
  observações de gravação, níveis de leitura e predefinições). As descrições do Design para o VoxCPM2 continuam em
  inglês, porque é o modelo que as lê. Clientes da API e do MCP continuam em inglês, a menos que peçam outro idioma com
  `engine.language`.
* **Notas da versão no seu idioma:** a janela Atualizações e o aviso de atualização mostram as notas de cada versão no
  idioma do aplicativo.
* **Entrada do menu e pedido do microfone traduzidos:** a entrada do aplicativo no menu do Linux e a pergunta do macOS
  sobre o acesso ao microfone seguem o idioma do sistema nos mesmos 15 idiomas.
* **O README em 15 idiomas,** cada um com os próprios botões de download; uma barra de idiomas abaixo do título alterna
  entre eles.
* **Todo texto cabe na menor janela:** nos 15 idiomas, em 1040×620, os títulos dos modos de Editar quebram em duas
  linhas em vez de invadir o card seguinte, o Livro mantém os botões Ler o livro e Pausar à vista (a parte das vozes
  rola), o menu de idiomas rola em vez de sair da janela, o menu de exportação mostra todos os controles de foto, e
  textos que eram cortados com "…" agora quebram a linha. Um teste verifica cada tela em cada idioma nesse tamanho.
* **Marcas de fala para todos os modelos:** escreva `[laugh]`, `[sigh]`, `[oh]`, `[ah]` ou `[hmm]` para um som,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]` ou `[angry]` para ler o resto da frase nesse estilo, e `[slow]` ou
  `[fast]` para a velocidade. O botão **Marcas** em Falar as insere e diz quais grupos o modelo escolhido não usa e
  qual modelo usa; elas ficam destacadas no texto, e uma linha abaixo dele lista as marcas que o modelo ignora. As
  mesmas marcas funcionam em Livro, Editar, na API e no MCP ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Um guia em Falar:** **Como as marcas funcionam**, na lista de Marcas, explica as marcas, o acento das palavras
  (`+` antes da vogal tônica) e os fonemas do OmniVoice, com um exemplo de cada; a seta dele volta para a lista. A
  contagem de palavras e a duração da fala foram para a linha abaixo da caixa de texto, e **Abrir arquivo de texto**
  virou um ícone, então a linha acima do texto cabe em todos os idiomas.
* **Falar percebe texto em outro idioma:** quando o texto parece estar em um idioma diferente do escolhido, uma linha
  abaixo de **Idioma** avisa, e **Trocar** escolhe o idioma do texto.
* **Quatro abas:** Voz (Gravar e Treinar atrás de um seletor "1 Gravar | 2 Treinar", com o progresso do treinamento na
  aba), Falar, Editar (antes Redub), Design; as abas têm a largura dos próprios nomes em todos os idiomas.
* **Um vídeo toca na barra do player:** a imagem dele aparece em miniatura ao lado do título em todas as telas. Um
  clique a mostra grande, e ali um clique pausa ou retoma; Esc, um clique fora dela ou outra aba a devolvem ao lugar.
  Um clique duplo (ou o botão de tela cheia) mostra só a imagem na tela inteira; Esc sai da tela cheia.
* **Volume na barra do player:** um controle deslizante e um botão de silenciar; o nível fica salvo para a próxima vez
  que o aplicativo for aberto.
* **As mensagens não cobrem mais os botões:** agora uma mensagem aparece abaixo da barra superior; antes ela cobria por
  alguns segundos o Gerar e os outros botões na parte de baixo de uma tela.
* **Editar sem voz:** a linha que pede para você adicionar uma voz quebra em vez de ficar por baixo do botão principal.
* **O modo Livro continua rápido com livros longos:** só os capítulos perto da parte visível da lista são montados, e
  o hash dos capítulos de um livro lido não é mais recalculado a cada redesenho. Com um livro de 46 capítulos,
  redesenhar Falar leva 0,85 ms em vez de 1,3 a 2,1 ms, e mover o ponteiro sobre ele, 0,35 ms por quadro em vez de
  0,5. As builds de desenvolvimento compilam as dependências otimizadas, o que as deixa cerca de três vezes mais
  rápidas.
* **Um Mac ocupado roda os modelos em vez de pará-los:** com muitos programas abertos, o macOS move a memória ociosa
  deles para o swap enquanto um modelo carrega, e o Mimvox parava o OmniVoice por causa disso com 30% da RAM
  disponível, então nada conseguia falar. Agora um modelo só é parado quando o Mac lê de volta a memória do swap, que é
  quando ele fica lento. Em um Mac de 24 GB com Chrome, Telegram e Cursor abertos, o OmniVoice volta a falar; ao lado
  de um programa que mantém 13 GB ocupados, ele ainda é parado em menos de um segundo.
