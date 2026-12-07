# Registro de alterações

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
