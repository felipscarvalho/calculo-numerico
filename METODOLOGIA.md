# Metodologia computacional

## Linguagem de programação

O trabalho foi desenvolvido em **Python**, considerando a versão 3.11 ou
superior. A linguagem foi escolhida por oferecer uma sintaxe adequada para a
implementação dos métodos numéricos e por possuir bibliotecas que auxiliam na
organização dos dados, na resolução de sistemas de mínimos quadrados e na
produção de tabelas e gráficos.

O código foi dividido em módulos, de modo que cada arquivo concentra uma parte
específica do problema:

- `interpolacao.py`: dados, interpolação de Lagrange e interpolação de Newton;
- `minimos_quadrados.py`: ajustes polinomiais e métricas;
- `integracao.py`: quadraturas e integrações analíticas;
- `graficos.py`: geração das figuras;
- `relatorio_resultados.py`: criação e exportação da tabela e do resumo;
- `main.py`: execução completa do programa.

## Bibliotecas empregadas

Foram utilizadas as seguintes bibliotecas:

- **NumPy**: construção da matriz de projeto, representação de polinômios,
  criação dos pontos usados nas curvas e resolução dos mínimos quadrados com
  `numpy.linalg.lstsq`;
- **Pandas**: organização da tabela comparativa e exportação para CSV;
- **Matplotlib**: construção e exportação dos gráficos em PNG com 300 DPI;
- **pytest**: execução dos testes automatizados dos métodos numéricos e dos
  arquivos gerados.

Também foram usados recursos da biblioteca padrão do Python:

- `math`, para o cálculo da raiz quadrada no RMSE;
- `pathlib`, para manipular diretórios e caminhos dos arquivos;
- `collections.abc.Sequence`, para indicar que as funções recebem sequências
  numéricas sem exigir um tipo específico de lista.

Não foi utilizada a biblioteca SciPy. Os métodos numéricos exigidos foram
programados diretamente.

## Organização dos dados

Os tempos e as velocidades fornecidos no problema foram armazenados em listas.
Os tempos estão em segundos e as velocidades em pés por segundo. Como existem
15 medições igualmente espaçadas, o intervalo de uma volta possui 14
subintervalos de 6 segundos.

Essas listas são compartilhadas pelos módulos responsáveis pelos cálculos. A
função de verificação do passo calcula as diferenças entre tempos consecutivos
e confirma se todas são iguais dentro de uma pequena tolerância numérica.

## Interpolação de Lagrange

A interpolação de Lagrange foi implementada explicitamente. Para cada ponto
conhecido, o programa calcula uma base de Lagrange por meio do produto dos
fatores que envolvem os demais tempos. Em seguida, cada base é multiplicada
pela velocidade correspondente e os termos são somados.

Essa estratégia permite avaliar diretamente o interpolador em qualquer
instante, incluindo o tempo de 15 segundos. Para a integração, o mesmo processo
é usado para construir os coeficientes do polinômio. A classe `Polynomial`, do
NumPy, auxilia somente nas operações de soma e multiplicação dos polinômios; a
fórmula de Lagrange continua sendo montada diretamente pelo programa.

## Interpolação de Newton

Na forma de Newton, primeiro é construída a tabela de diferenças divididas. A
primeira coluna recebe as velocidades medidas, e cada coluna seguinte é
calculada a partir da coluna anterior. Os primeiros elementos de cada coluna
formam os coeficientes do polinômio de Newton.

A avaliação do polinômio é feita por multiplicação aninhada, semelhante ao
método de Horner. Essa forma evita expandir o polinômio sempre que se deseja
calcular uma velocidade. Para a integração, os produtos da forma de Newton são
expandidos uma única vez para obter os coeficientes em potências crescentes.

Lagrange e Newton representam o mesmo polinômio interpolador. Por isso, o
programa e os testes comparam os valores e as integrais obtidos pelas duas
formas.

## Ajustes por mínimos quadrados

Foram ajustados polinômios de graus 2 e 3. Para cada grau, o programa constrói
uma matriz de projeto cujas colunas correspondem às potências do tempo. No
ajuste quadrático são usadas as colunas `1`, `t` e `t²`; no ajuste cúbico também
é incluída a coluna `t³`.

Os coeficientes são calculados com `numpy.linalg.lstsq`. Dessa forma, não é
necessário calcular explicitamente a matriz inversa de \(A^T A\), evitando uma
operação menos estável numericamente.

Depois do ajuste, os polinômios são avaliados nos tempos medidos e em 15
segundos. Os resíduos são calculados como a diferença entre a velocidade
observada e a velocidade estimada. A partir deles são obtidas as métricas SSE,
MSE, RMSE e o coeficiente de determinação \(R^2\).

## Regra dos trapézios composta

A regra dos trapézios foi implementada diretamente para dados com passo
uniforme. O programa soma metade do primeiro valor, os valores internos e
metade do último valor. O resultado é multiplicado pelo passo entre as
medições.

Antes do cálculo, o espaçamento dos tempos é verificado. O método foi testado
com uma função linear, para a qual a regra dos trapézios fornece a integral
exata.

## Regra de Simpson 1/3 composta

Simpson 1/3 composto também foi implementado diretamente. Após verificar o
espaçamento uniforme, o programa confirma que a quantidade de subintervalos é
par. Os valores de índices ímpares recebem peso 4, enquanto os valores de
índices pares internos recebem peso 2. Os valores das extremidades recebem peso
1.

No conjunto do problema existem 14 subintervalos, portanto o método pode ser
aplicado a todos os dados. Sua implementação foi testada com um polinômio
cúbico, para o qual Simpson 1/3 é exato, além de um teste que confirma a rejeição
de uma quantidade ímpar de subintervalos.

## Integração analítica dos polinômios

Os coeficientes polinomiais são armazenados em ordem crescente de potência. A
integração analítica é realizada termo a termo: cada coeficiente é dividido
pela nova potência, e a antiderivada é avaliada nos limites do intervalo.

Para o interpolador de grau 14, os tempos são transformados para o intervalo
`[-1, 1]` antes da expansão. Essa normalização reduz a magnitude dos
coeficientes e diminui problemas de arredondamento. Depois da integração na
variável normalizada, aplica-se o fator de escala da mudança de variável para
obter a distância no intervalo original de 0 a 84 segundos.

Os polinômios de mínimos quadrados são integrados diretamente entre 0 e 84
segundos. Como a velocidade está em pés por segundo e o tempo em segundos, o
resultado das integrações é obtido em pés. A conversão para metros é apresentada
apenas como informação complementar, usando o fator `0,3048`.

## Comparação e exportação dos resultados

O programa calcula a distância pelos seguintes procedimentos:

- trapézios composto;
- Simpson 1/3 composto;
- integral do interpolador de Lagrange;
- integral do interpolador de Newton;
- integral do ajuste de grau 2;
- integral do ajuste de grau 3.

As distâncias são organizadas em um `DataFrame` do Pandas e exportadas para um
arquivo CSV. Também é criado um resumo textual contendo as estimativas de
velocidade em 15 segundos, as métricas dos ajustes e as distâncias calculadas.

## Gráficos

As curvas são avaliadas em uma malha com vários pontos entre 0 e 84 segundos
para produzir uma visualização contínua. São gerados cinco gráficos:

1. dados experimentais;
2. interpolação e estimativa em 15 segundos;
3. ajustes de graus 2 e 3;
4. comparação completa dos modelos;
5. resíduos dos ajustes.

Todos os gráficos apresentam título, identificação dos eixos, unidades, grade e
legenda. Os arquivos são salvos em PNG com resolução de 300 DPI.

## Verificação computacional

Os testes automatizados verificam propriedades matemáticas conhecidas e o
funcionamento completo do programa. Entre os testes estão a passagem dos
interpoladores pelos pontos fornecidos, a equivalência entre Lagrange e Newton,
a exatidão dos trapézios para função linear, a exatidão de Simpson para
polinômio cúbico, a integração de polinômios conhecidos e a geração dos arquivos
finais.

Ao executar `main.py`, o programa realiza todos os cálculos, mostra a tabela
comparativa no terminal e salva o CSV, o resumo textual e os gráficos na pasta
`resultados/`.
