# Dados do Mini-Copilot

## Origem
Oito repositórios open source clonados em `fontes/` (veja `docs/fontes.csv`, com URL, commit e licença de cada um). Os clones não são versionados no Git; o commit de cada fonte está registrado no manifesto.

## Os 5 Vs
- **Volume:** 2.693.666 caracteres no dataset final, de arquivos Java, HTML e SQL. Volume pequeno, adequado a uma CPU.
- **Velocidade:** dados estáticos, coletados uma vez e processados em lote. Não há ingestão contínua.
- **Variedade:** três formatos de texto de código-fonte (Java, HTML com Tailwind e SQL), com estrutura diferente entre si. Vocabulário de 97 caracteres.
- **Veracidade:** havia duplicatas e quase duplicatas (classes geradas por máquina, como Customer1449Service), cabeçalhos de licença repetidos em milhares de arquivos e desequilíbrio (98% Java no início). Tratamento: deduplicação por hash MD5 do texto normalizado (números viram 0), remoção do cabeçalho de licença e limite de volume por extensão.
- **Valor:** base para treinar um modelo de linguagem de código com fins didáticos.

## Camadas (situação atual)
- Dados brutos: `fontes/` (clones dos repositórios).
- Dados tratados: `dados/dataset.txt` (gerado por `scripts/montar_dataset.py`, versionado com DVC).
- Formalizar as camadas RAW, Silver e Gold é um próximo passo.

## Divisão treino e validação
- Validação: repositórios inteiros (spring-petclinic, spring-petclinic-microservices e windmill-dashboard), cerca de 22% dos caracteres. Os dois petclinic ficam juntos por serem parentes.
- Limitações reconhecidas: ainda não há conjunto de teste final independente, e o vocabulário é construído antes da divisão.