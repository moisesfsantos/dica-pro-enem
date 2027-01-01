# APOSTILA DIGITAL: DICA PRO ENEM
**Matéria:** Matemática e suas Tecnologias  
**Tópicos:** Geometria Plana, Geometria Espacial e Análise Combinatória  

---

## 1. TÍTULO E INTRODUÇÃO TEÓRICA

### A Tríade da Matemática no ENEM: Domine Geometria Plana, Espacial e Análise Combinatória

Seja bem-vindo ao seu material definitivo de preparação da **Dica pro Enem**. Se existe um núcleo de conteúdos que define a sua nota em Matemática e suas Tecnologias, é a junção da Geometria (Plana e Espacial) com a Análise Combinatória. Juntos, esses tópicos costumam representar entre 30% e 40% de toda a prova de Matemática do exame.

Compreender esses três pilares não se trata apenas de memorizar fórmulas isoladas, mas de desenvolver a **visão espacial**, a **capacidade de abstração** e a **interpretação lógica de cenários do cotidiano**. O ENEM é uma prova contextualizada: ele não pedirá a área de um triângulo genérico, mas sim a quantidade de piso necessária para cobrir uma sala retangular com um detalhe triangular no canto; não pedirá a combinação simples de $n$ elementos, mas de quantas formas diferentes uma comissão de estudantes pode ser formada para defender um projeto ambiental.

Ao longo desta apostila, você aprenderá as bases teóricas essenciais, os atalhos de resolução e a engenharia de pensamento exigida pela banca do INEP para garantir o seu alto desempenho.

---

## 2. CONCEITOS CHAVE

---

### PARTE A: GEOMETRIA PLANA

A Geometria Plana estuda as figuras bidimensionais (que possuem apenas comprimento e largura). No ENEM, os tópicos de maior recorrência são o cálculo de áreas, perímetros, relações métricas no triângulo retângulo e propriedades dos círculos.

#### 1. Perímetro vs. Área
*   **Perímetro ($P$):** É a soma de todos os lados de uma figura plana (medida linear, expressa em $m$, $cm$, $km$).
*   **Área ($A$):** É a medida da superfície interna da figura (medida bidimensional, expressa em $m^2$, $cm^2$).

#### 2. Principais Áreas de Figuras Planas
*   **Quadrado:** $A = L^2$
*   **Retângulo:** $A = b \cdot h$ (base $\times$ altura)
*   **Triângulo Qualquer:** $A = \frac{b \cdot h}{2}$
*   **Triângulo Equilátero:** $A = \frac{L^2 \sqrt{3}}{4}$
*   **Trapézio:** $A = \frac{(B + b) \cdot h}{2}$ (Base Maior + base menor $\times$ altura divididos por 2)
*   **Círculo:** $A = \pi \cdot r^2$ (onde $r$ é o raio). Lembramos que o **Comprimento da Circunferência** é $C = 2 \cdot \pi \cdot r$.

#### 3. Teorema de Pitágoras
Aplicável exclusivamente a triângulos retângulos (que possuem um ângulo de $90^\circ$):
$$a^2 = b^2 + c^2$$
Onde $a$ é a **hipotenusa** (maior lado, oposto ao ângulo reto) e $b$ e $c$ são os **catetos**.

---

### PARTE B: GEOMETRIA ESPACIAL

A Geometria Espacial adiciona a terceira dimensão: a **profundidade**. No ENEM, as questões cobram projeção ortogonal (visão espacial), cálculo de volumes, áreas de superfície e relações de escala.

#### 1. Prismas e Cilindros (Corpos de seção constante)
Possuem duas bases congruentes e paralelas. O volume é calculado multiplicando a área da base pela altura:
$$V = A_b \cdot h$$
*   **Cilindro:** A base é um círculo ($A_b = \pi \cdot r^2$), logo: $V = \pi \cdot r^2 \cdot h$.
*   **Paralelepípedo / Bloco Retangular:** $V = a \cdot b \cdot c$ (comprimento $\times$ largura $\times$ altura).
*   **Cubo:** $V = a^3$.

#### 2. Pirâmides e Cones (Corpos afunilados)
Possuem apenas uma base e afunilam até um vértice superior. Seu volume é sempre **um terço** do volume de um prisma com a mesma base e altura:
$$V = \frac{1}{3} \cdot A_b \cdot h$$
*   **Cone:** A base é um círculo, logo: $V = \frac{1}{3} \cdot \pi \cdot r^2 \cdot h$.

#### 3. Esferas
$$V = \frac{4}{3} \cdot \pi \cdot r^3 \quad \text{e} \quad A_{\text{superfície}} = 4 \cdot \pi \cdot r^2$$

#### 4. Conversão de Unidades de Volume (Fundamental para o ENEM)
*   $1 \text{ m}^3 = 1.000 \text{ litros}$
*   $1 \text{ dm}^3 = 1 \text{ litro}$
*   $1 \text{ cm}^3 = 1 \text{ mL}$

#### 5. Razão de Semelhança e Escala em Superfície e Volume
Se a escala linear entre dois objetos é $k$:
*   A razão entre suas comprimentos/perímetros é $k$.
*   A razão entre suas **áreas** é $k^2$.
*   A razão entre seus **volumes** é $k^3$.

---

### PARTE C: ANÁLISE COMBINATÓRIA

A Análise Combinatória é o ramo da matemática dedicado a desenvolver métodos de contagem de possibilidades sem a necessidade de enumerar elemento por elemento.

#### 1. Princípio Fundamental da Contagem (PFC)
Se uma decisão $D_1$ pode ser tomada de $m$ maneiras e, em seguida, uma decisão $D_2$ pode ser tomada de $n$ maneiras:
*   A regra do **"E" (multiplicação):** O número total de formas de tomar a decisão $D_1$ **E** $D_2$ é $m \times n$.
*   A regra do **"OU" (adição):** Se as decisões forem mutuamente exclusivas ($D_1$ **OU** $D_2$), soma-se $m + n$.

#### 2. Fatorial ($n!$)
Representa o produto de um número inteiro positivo por todos os seus antecessores até o 1:
$$n! = n \cdot (n-1) \cdot (n-2) \cdot \dots \cdot 1 \quad (\text{Convenção: } 0! = 1 \text{ e } 1! = 1)$$

#### 3. Permutação Simples
Utilizada quando queremos organizar ou reordenar **todos** os $n$ elementos disponíveis de um grupo.
$$P_n = n!$$

#### 4. Arranjo vs. Combinação (A pergunta fundamental)
Diante de um problema onde você deve escolher um subgrupo de $p$ elementos a partir de um total de $n$ elementos, faça a pergunta: **"A ORDEM DOS ELEMENTOS IMPORTA NO RESULTADO?"**

*   **Se a resposta for SIM $\rightarrow$ ARRANJO:** A alteração na ordem dos elementos escolhidos gera um resultado/grupo novo (ex.: senhas, pódio de corrida, cargos como Presidente e Vice).
    $$A_{n, p} = \frac{n!}{(n - p)!}$$

*   **Se a resposta for NÃO $\rightarrow$ COMBINAÇÃO:** A alteração na ordem dos elementos não muda o grupo (ex.: comissão de alunos, salada de frutas, escolha de ingredientes de uma pizza, jogos de loteria).
    $$C_{n, p} = \frac{n!}{p! \cdot (n - p)!}$$

---

## 3. EXEMPLOS PRÁTICOS APLICADOS AO ENEM

---

### Exemplo 1: Geometria Plana (Cálculo de Área e Custo)

**Cenário:** Um município planeja revitalizar uma praça retangular de $30 \text{ m}$ por $40 \text{ m}$. No centro dessa praça, será construído um canteiro circular de flores com raio igual a $10 \text{ m}$. O restante da área da praça será coberto por grama sintética, que custa R$ 50,00 o metro quadrado. (Considere $\pi = 3$).

**Resolução:**
1. **Área Total da Praça (Retângulo):**
   $$A_{\text{praça}} = 30 \cdot 40 = 1.200 \text{ m}^2$$

2. **Área do Canteiro (Círculo):**
   $$A_{\text{canteiro}} = \pi \cdot r^2 = 3 \cdot (10)^2 = 3 \cdot 100 = 300 \text{ m}^2$$

3. **Área a ser gramada:**
   $$A_{\text{grama}} = A_{\text{praça}} - A_{\text{canteiro}} = 1.200 - 300 = 900 \text{ m}^2$$

4. **Custo Total:**
   $$\text{Custo} = 900 \cdot 50 = \text{R\$ } 45.000,00$$

---

### Exemplo 2: Geometria Espacial (Volume e Escala)

**Cenário:** Uma empresa de maquetes construiu o protótipo de um reservatório de água no formato de um cilindro reto. O protótipo tem altura de $10 \text{ cm}$ e raio da base de $4 \text{ cm}$, na escala $1:100$. Qual é a capacidade máxima de armazenamento, em litros, do reservatório real? (Considere $\pi = 3$).

**Resolução:**
1. **Volume no Protótipo ($V_{\text{maquete}}$):**
   $$V_{\text{maquete}} = \pi \cdot r^2 \cdot h = 3 \cdot (4)^2 \cdot 10 = 3 \cdot 16 \cdot 10 = 480 \text{ cm}^3$$

2. **Aplicação da Escala para Volume:**
   Como a escala linear é $k = 1:100 = 100$, a razão entre os volumes é $k^3 = 100^3 = 1.000.000$.
   $$V_{\text{real}} = V_{\text{maquete}} \cdot 1.000.000 = 480 \cdot 1.000.000 = 480.000.000 \text{ cm}^3$$

3. **Conversão de $\text{cm}^3$ para Litros:**
   Sabemos que $1 \text{ L} = 1.000 \text{ cm}^3$.
   $$V_{\text{real em litros}} = \frac{480.000.000}{1.000} = 480.000 \text{ litros}$$

---

### Exemplo 3: Análise Combinatória (Escolha de Comissão)

**Cenário:** O grêmio estudantil de uma escola é formado por 6 diretores e 8 conselheiros. Para organizar a feira de ciências, deve-se formar uma comissão composta por 2 diretores e 3 conselheiros. De quantas maneiras distintas essa comissão pode ser formada?

**Resolução:**
1. **Análise do Problema:** A ordem de escolha das pessoas dentro da comissão não altera a comissão (Marta e João é o mesmo grupo que João e Marta). Trata-se de um problema de **Combinação**.

2. **Escolha dos Diretores ($C_{6, 2}$):**
   $$C_{6, 2} = \frac{6!}{2!(6-2)!} = \frac{6 \cdot 5 \cdot 4!}{2 \cdot 1 \cdot 4!} = \frac{30}{2} = 15$$

3. **Escolha dos Conselheiros ($C_{8, 3}$):**
   $$C_{8, 3} = \frac{8!}{3!(8-3)!} = \frac{8 \cdot 7 \cdot 6 \cdot 5!}{3 \cdot 2 \cdot 1 \cdot 5!} = \frac{336}{6} = 56$$

4. **Aplicação do Princípio Fundamental da Contagem (PFC):**
   Precisamos escolher 2 diretores **E** 3 conselheiros. Logo, multiplicamos as possibilidades:
   $$\text{Total} = 15 \cdot 56 = 840 \text{ maneiras}$$

---

## 4. DICA DE OURO DO INEP

A prova do ENEM é regida pela **TRI (Teoria de Resposta ao Item)**, um sistema anti-chute que avalia a coerência pedagógica do candidato. Em Matemática, errar questões fáceis e acertar questões difíceis derruba o seu score. 

Aqui estão os padrões e "armadilhas" que a banca do INEP sempre utiliza nestes três tópicos:

### 1. Nas alternativas de Análise Combinatória: As fórmulas abertas
Nas provas recentes do ENEM, a maioria das questões de Análise Combinatória **não exige que você efetue os cálculos até o número final**. O INEP costuma colocar nas alternativas a própria estrutura da fórmula. 
*   *Dica estratégica:* Antes de perder tempo multiplicando fatoriais gigantes, olhe para as alternativas! Se elas contiverem expressões como $\frac{10!}{3!7!}$, apenas monte a equação correta.

### 2. Em Geometria Espacial: A Pegadinha das Unidades de Escala
Ao trabalhar com escalas, se o enunciado pede a área ou o volume no mundo real e te dá a escala em medida linear (ex: $1:50$), **nunca multiplique a área apenas por 50!** 
*   Para **Área**, a proporção é por $50^2 = 2.500$. 
*   Para **Volume**, a proporção é por $50^3 = 125.000$. 
*   Ignorar o expoente é a opção do destrator (pegadinha) mais assinalada da prova.

### 3. Em Geometria Plana: O valor aproximado de $\pi$
Nunca substitua $\pi$ por $3,14$ ou por $3$ a menos que o enunciado determine explicitamente (ex: "considere $\pi = 3$"). Se o texto não falar nada, as alternativas conterão a constante $\pi$ em sua resposta final (ex: $50\pi$).

---

## 5. APLICAÇÃO PRÁTICA NA PROVA

Para otimizar o seu tempo e maximizar sua pontuação de TRI no dia do exame, siga este passo a passo durante a resolução da prova de Matemática:

### Passo 1: Leitura do Comando Primeiro
Antes de ler o texto motivador completo da questão, leia diretamente a **última frase** (o comando) e as **alternativas**. Isso indica imediatamente o foco da questão:
*   Se as alternativas estão em $m^3$ ou $L$, trata-se de Volume.
*   Se as alternativas contêm fatoriais ou somas/produtos de frações, trata-se de Combinatória.

### Passo 2: Triagem e Classificação de Dificuldade
Aplique a gestão de tempo por TRI:
1. **Questões de Visão Espacial e Projeção Ortogonal:** São consideradas **FÁCEIS**. Devem ser resolvidas na primeira varredura da prova. Não exija cálculos, apenas visualização mental.
2. **Questões de Área e Perímetro Diretas (Plana):** Classificação **MÉDIA**. Resolva em seguida. Cuidado apenas com trocas de unidades ($cm$ para $m$).
3. **Questões de Análise Combinatória complexas (com múltiplos casos) e Troca de Escala Tridimensional:** Classificação **MÉDIA A DIFÍCIL**. Se o raciocínio não fluir nos primeiros 45 segundos, marque um símbolo de atenção, pule e volte a elas no final da prova.

### Passo 3: O "Rascunho Organizado"
Em Geometria e Combinatória, o erro por desatenção visual é alto. Divida a folha de rascunho em blocos numerados. Ao calcular áreas compostas (ex: área total = retângulo + semicírculo), anote separadamente:
*   $A_1 = \text{resultado}$
*   $A_2 = \text{resultado}$
*   $A_{\text{total}} = A_1 + A_2$

Essa organização evita a perda de dados no meio de contas extensas e garante que você não assinale uma resposta intermediária — uma estratégia recorrente utilizada pelas opções incorretas da banca.