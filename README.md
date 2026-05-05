Desafio 1: Sistema de Votação de Representantes

1. Qual problema o programa resolve?
Em uma eleição de representantes de classe, é necessário registrar os votos dos alunos de forma organizada, contar os votos de cada candidato e declarar o vencedor. O programa resolve esse problema permitindo que os votos sejam digitados um a um, validando entradas inválidas, e ao final exibindo o resultado. Caso haja empate, uma segunda votação é aberta automaticamente apenas entre os candidatos empatados.

2. Quais estruturas foram utilizadas?
Lista (list): usada para armazenar todos os votos digitados pelos usuários ao longo da votação. O método .append() adiciona cada voto à lista e o método .count() conta quantas vezes cada candidato aparece nela. A estrutura de repetição while True mantém o programa em execução até que o usuário digite 'fim'. As condicionais if/elif/else tratam as opções de voto válido, inválido e encerramento. Em caso de empate, uma nova lista de votos é criada para a segunda rodada.

3. Como executar o programa?
Pré-requisito: ter o Python instalado na máquina.
Rode o arquivo
Dentro do terminal realize as ações solicitadas pelo programa

4. Exemplo simples de entrada e saída:
=== Sistema de Votação de Representantes ===
Candidatos: 
1. Ana
2. Bruno
3. Carlos
Digite o nome do candidato (digite fim para encerrar): 

Digite seu voto: ana
Voto registrado!

Digite seu voto: bruno
Voto registrado!

Digite seu voto: carlos
Voto registrado!

Digite seu voto: ana  
Voto registrado!

Digite seu voto: bruno
Voto registrado!

Digite seu voto: fim

=== Resultado da Votação ===
Total de votos: 5
Ana: 2 voto(s)
Bruno: 2 voto(s)
Carlos: 1 voto(s)

Empate entre: ['Ana', 'Bruno']

=== Abrindo segunda votação entre os empatados ===

Candidatos: ['Ana', 'Bruno']
Digite 'fim' para encerrar a votação.

=== Abrindo segunda votação entre os empatados ===
Candidatos: ['Ana', 'Bruno']
Digite seu voto: Ana
Voto registrado!
Digite seu voto: fim
Vencedor: Ana

Desafio 2: Editor de Texto com Opção de Desfazer
1. Qual problema o programa resolve
Editores de texto precisam oferecer a opção de desfazer a última ação realizada. O programa simula esse comportamento: o usuário digita palavras que são armazenadas em sequência e, ao escolher desfazer, a última palavra inserida é removida. Isso representa o conceito de pilha (LIFO — Last In, First Out): a última ação é sempre a primeira a ser desfeita.

2. Quais estruturas foram utilizadas
Lista (list) usada como pilha: o método .append() empilha cada palavra digitada no topo da lista e o método .pop() remove e retorna a última palavra inserida, simulando o comportamento LIFO. O laço while True mantém o menu ativo até o usuário escolher sair. As condicionais if/elif/else tratam cada opção do menu. Para exibir o texto, um laço for percorre a lista e monta uma string com as palavras separadas por espaço.

3. Como executar o programa
Pre-requisito: ter o Python instalado. 
Passo a passo para executar o programa:
-	Com o arquivo aberto
-	Abra o terminal na pasta onde o arquivo foi salvo.
-	Rode o codigo
-	Interaja com o menu digitando o numero da opcao desejada e siga a instrução dada pelo sistema.

4. Exemplo simples de entrada e saída
EDITOR DE TEXTO
[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 1
Digite uma palavra: minha
Palavra adicionada: minha

[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 1
Digite uma palavra: terra
Palavra adicionada: terra

[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 3
Texto atual: minha terra

[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 2
Palavra removida: terra

[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 3
Texto atual: minha

[1] - Digitar palavra
[2] - Desfazer última palavra
[3] - Mostrar texto
[4] - Sair
Escolha uma opção: 4
Encerrando editor.

Desafio 3: Secretaria Acadêmica — Fila de Atendimento

1. Qual problema o programa resolve
Em secretarias universitarias, o atendimento deve seguir a ordem de chegada: o primeiro aluno a entrar na fila deve ser o primeiro a ser atendido. Sem um sistema organizado, esse controle pode gerar confusao e injusticas.
Este programa simula uma fila de atendimento digital, permitindo que o atendente registre a chegada de novos alunos, chame o proximo da fila, visualize quem esta aguardando e encerre o sistema quando necessario.

2. Quais estruturas foram utilizadas
O programa utiliza apenas recursos basicos de Python, adequados para o primeiro semestre do curso de Ciencias da Computacao.
-	Lista (list): armazena os nomes dos alunos na fila.
-	append(): adiciona um novo aluno ao final da fila.
-	pop(0): remove e retorna o aluno do inicio da fila, aplicando o conceito FIFO (First In, First Out).
-	while True: mantem o menu rodando continuamente ate o usuario optar por sair.
-	if / elif / else: controla qual acao executar conforme a opcao digitada pelo usuario.
-	for + range(len()): percorre a fila para exibir os alunos numerados.
-	len(): verifica se a fila esta vazia antes de realizar operacoes sobre ela.
-	input() e print() com f-strings: responsaveis pela interacao com o usuario, lendo entradas e exibindo mensagens formatadas.
O conceito central aplicado e o FIFO (First In, First Out): o primeiro aluno a entrar na fila e sempre o primeiro a ser atendido, simulando o funcionamento de uma fila real.

3. Como executar o programa?
Pre-requisito: ter o Python instalado. 
Passo a passo para executar o programa:
-	Com o arquivo aberto
-	Abra o terminal na pasta onde o arquivo foi salvo.
-	Rode o codigo
-	Interaja com o menu digitando o numero da opcao desejada e pressionando Enter.

4. Exemplo de entrada e saida
SECRETARIA ACADEMICA
[1] - Retirar senha
[2] - Chamar proximo aluno
[3] - Mostrar fila
[4] - Sair
Escolha uma opcao: 1
Nome do aluno: Marco
Marco entrou na fila de atendimento.
 
[1] - Retirar senha
[2] - Chamar proximo aluno
[3] - Mostrar fila
[4] - Sair
Escolha uma opcao: 3
Fila atual:
1o - Marco
 
[1] - Retirar senha
[2] - Chamar proximo aluno
[3] - Mostrar fila
[4] - Sair
Escolha uma opcao: 2
Chamando aluno: Marco
 
[1] - Retirar senha
[2] - Chamar proximo aluno
[3] - Mostrar fila
[4] - Sair
Escolha uma opcao: 3
A fila esta vazia.

Quando a fila esta vazia, as opcoes de chamar proximo aluno e mostrar fila exibem a mensagem 'A fila esta vazia.', evitando erros no programa.


