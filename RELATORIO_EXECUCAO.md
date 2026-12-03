# Relatório de Execução - TrendsIA P0

## 1. Evolução por nível

**Básico:** desenvolvimento da primeira versão funcional do Organizador de Anotações, uma aplicação de linha de comando (CLI) em Python que recebe anotações textuais e utiliza um Modelo de Linguagem de Grande Escala (LLM), por meio de uma API, para identificar e organizar as tarefas mencionadas em listas numeradas, acompanhadas de seus respectivos prazos. As credenciais de acesso são armazenadas em variáveis de ambiente.

**Intermediário:** aprimoramento da aplicação, com a reorganização do código em módulos e funções com responsabilidades específicas, validação das entradas e configurações, preparação e processamento das solicitações ao modelo e tratamento de erros relacionados à autenticação, à comunicação com a API e às respostas recebidas. Também foram implementadas mensagens de erro compreensíveis e testes automatizados com `pytest`, incluindo simulações de diferentes cenários sem a necessidade de chamadas reais à API, além de testes de integração com o serviço.

**Avançado:** consolidação do projeto por meio do aprimoramento da documentação, da elaboração deste relatório, da validação da aplicação em um ambiente limpo e da gravação de um vídeo de demonstração. Também foram implementados registros de execução com `logging`, armazenados em arquivos individuais em uma pasta local ignorada pelo Git. A implementação foi testada, verificando a criação automática da pasta, a geração dos arquivos e o registro dos principais eventos, sem exposição de credenciais ou do conteúdo das anotações. Além disso, foi acrescentado um teste aos testes reais da aplicação, que permitiu identificar uma falha existente desde a implementação inicial do P0 Básico. Por fim, o README foi atualizado com informações sobre outros provedores compatíveis com a estrutura de comunicação adotada e com uma complementação da seção de limitações do projeto.

## 2. Decisões principais

### Decisões que cabem a você

| Decisão                                                    | Escolha                                                                                                                                                                                               |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Qual problema será resolvido                               | Extrair tarefas e identificar seus prazos a partir de anotações escritas em linguagem natural                                                                                                         |
| Quem possui essa necessidade                               | Pessoas que utilizam anotações em texto para registrar tarefas e têm dificuldade em organizá-las de maneira padronizada                                                                               |
| Qual será a entrada                                        | Anotações escritas em linguagem natural                                                                                                                                                               |
| Qual será a saída                                          | Lista numerada de tarefas, com suas respectivas descrições e prazos identificados                                                                                                                     |
| Por que um LLM é adequado                                  | Porque consegue interpretar entradas em diferentes formatos e estruturas de linguagem natural, algo que seria mais limitado em um algoritmo baseado exclusivamente em regras predefinidas             |
| Como será utilizada a interface de acesso ao LLM escolhido | Por meio de uma API REST, utilizando configurações como URL-base, chave de API e identificador do modelo                                                                                              |
| Quais parâmetros disponibilizados serão configurados       | **Obrigatórios:** URL-base do provedor, chave de API e identificador do modelo. **Opcionais:** caminho do endpoint de chat, limite máximo de tokens da resposta e tempo máximo de espera, em segundos |
| Como o código será organizado                              | Com os arquivos `README.md`, `RELATORIO_EXECUCAO.md`, `requirements.txt` e `.env.example` na pasta principal; os módulos da aplicação na pasta `src`; e os testes na pasta `tests`                    |
| Quais erros receberão tratamento específico                | Erros de configuração dos parâmetros e falhas nas principais requisições HTTP, incluindo problemas de autenticação, indisponibilidade e comunicação                                                   |
| Quais casos serão utilizados nos testes                    | Cenários críticos que podem comprometer a execução da aplicação, incluindo configurações inválidas, entradas inadequadas, falhas de comunicação e respostas inesperadas                               |

### Decisões dentro do projeto

| Decisão                                               | Alternativa considerada                                      | Justificativa                                                                                                                                                                                |
| ----------------------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Permitir a utilização de diferentes provedores de LLM | Desenvolver a aplicação para um provedor específico          | Flexibilizar a escolha do modelo utilizado, permitindo a configuração de outros provedores que ofereçam uma API compatível com a estrutura implementada                                      |
| Utilizar `requests` para comunicação com o LLM        | Utilizar um SDK específico do provedor                       | Manter a comunicação baseada em requisições HTTP e reduzir a dependência de bibliotecas específicas de um provedor                                                                           |
| Remover o campo de responsável da resposta            | Identificar o responsável pela tarefa descrita na anotação   | Evitar redundância, pois o programa já apresenta diretamente o responsável no contexto da descrição da tarefa                                                                                |
| Remover a temperatura dos parâmetros configuráveis    | Permitir a utilização de uma temperatura personalizada       | Priorizar respostas mais consistentes e reduzir variações decorrentes de diferentes configurações desse parâmetro. Foi considerada suficiente a utilização do comportamento padrão do modelo |
| Utilizar `pytest` com chamadas simuladas              | Utilizar a biblioteca padrão `unittest`                      | O `pytest` permite escrever testes de maneira mais concisa e oferece mensagens detalhadas para auxiliar na identificação de falhas                                                           |
| Utilizar o módulo `logging` para registrar a execução | Utilizar apenas mensagens exibidas no terminal com `print()` | Manter registros persistentes das execuções, facilitando a identificação de falhas sem misturar informações de diagnóstico com a saída apresentada ao usuário                                |

## 3. Testes e resultados

### Testes simulados

| Teste                            | Entrada ou situação                       | Resultado esperado                                    | Resultado obtido |
| -------------------------------- | ----------------------------------------- | ----------------------------------------------------- | ---------------- |
| Carregamento de configuração     | Variáveis de ambiente válidas             | Carregar as configurações corretamente                | Aprovado         |
| Credencial ausente               | Chave de API não informada                | Informar erro de configuração                         | Aprovado         |
| URL ausente                      | URL da API não informada                  | Informar erro de configuração                         | Aprovado         |
| Parâmetro numérico inválido      | `LLM_MAX_TOKENS=abc`                      | Informar configuração numérica inválida               | Aprovado         |
| Timeout negativo                 | `LLM_TIMEOUT=-60`                         | Informar configuração de timeout inválida             | Aprovado         |
| Credencial inválida              | Resposta HTTP 401 simulada                | Informar credencial inválida                          | Aprovado         |
| Acesso não autorizado            | Resposta HTTP 403 simulada                | Informar acesso não autorizado                        | Aprovado         |
| Modelo indisponível              | Resposta HTTP 503 simulada                | Informar indisponibilidade temporária                 | Aprovado         |
| Limite de solicitações           | Resposta HTTP 429 simulada                | Informar limite de solicitações atingido              | Aprovado         |
| Timeout                          | Exceção de timeout simulada               | Informar que o tempo limite foi excedido              | Aprovado         |
| Falha de conexão                 | Exceção de conexão simulada               | Informar falha de comunicação                         | Aprovado         |
| Resposta vazia                   | Conteúdo vazio ou contendo apenas espaços | Rejeitar a resposta                                   | Aprovado         |
| Formato inesperado               | JSON sem a estrutura esperada             | Informar resposta inválida                            | Aprovado         |
| Resposta válida                  | Conteúdo estruturado simulado             | Retornar o conteúdo recebido                          | Aprovado         |
| Anotação vazia                   | Texto vazio                               | Rejeitar a entrada                                    | Aprovado         |
| Anotação contendo apenas espaços | Texto composto somente por espaços        | Rejeitar a entrada                                    | Aprovado         |
| Organização de anotação válida   | Anotação contendo tarefas                 | Processar a anotação e retornar a resposta organizada | Aprovado         |
**Resultado geral:** 17 testes automatizados executados com sucesso, utilizando `pytest`, com duração total de 0,33 segundo.

Os testes foram realizados de forma automatizada, utilizando chamadas simuladas para verificar o comportamento da aplicação diante de diferentes cenários. Dessa forma, foi possível validar o carregamento das configurações, a comunicação com o cliente LLM, o tratamento de exceções e a organização das anotações sem depender de chamadas reais à API.

### Testes reais

| Teste                                                    | Situação                                                                                                                      | Resultado esperado                                                 | Resultado obtido                                                                                                                                               |
| :------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Conexão com o provedor                                   | Chamada ao endpoint do Gemini                                                                                                 | Resposta HTTP 200 com conteúdo                                     | Conexão validada em execução anterior (commit `6007e63`); posteriormente, a comunicação foi adaptada para requisições HTTP com `requests` (commit `c75a496`).  |
| Fluxo de sucesso                                         | Anotação com duas ou mais tarefas e prazos                                                                                    | Lista numerada com `Tarefa` e `Prazo`                              | Resposta obtida no formato solicitado.                                                                                                                         |
| Entrada vazia                                            | Pressionar Enter sem informar texto                                                                                           | Mensagem de erro sem chamada ao LLM                                | Mensagem de validação exibida, sem requisição à API.                                                                                                           |
| Timeout                                                  | Solicitação que excede o tempo limite configurado                                                                             | Mensagem informando o tempo limite excedido                        | Mensagem: "A solicitação excedeu o tempo limite de espera."                                                                                                    |
| Modelo sobrecarregado                                    | Requisição realizada enquanto o modelo está temporariamente indisponível                                                      | Mensagem informando a sobrecarga do modelo                         | Mensagem: "O modelo está temporariamente sobrecarregado. Tente novamente em alguns instantes."                                                                 |
| Modelo inexistente                                       | Configuração com identificador de modelo incorreto `LLM_MODEL=-3.5-flash`                                                     | Mensagem indicando modelo ou endereço não encontrado               | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                     |
| Caminho incorreto                                        | Configuração com identificador de caminho de API incorreto `LLM_API_PATH=/chat/completions/oi`                                | Mensagem indicando modelo ou endereço não encontrado               | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                     |
| Entrada contendo apenas espaços                          | Inserção de caracteres de espaço, sem texto válido                                                                            | Mensagem de validação sem chamada ao LLM                           | Mensagem: "A anotação não pode estar vazia."                                                                                                                   |
| Entrada de anotação com quatro tarefas e prazos variados | Requisição realizada com 1000 tokens, tempo de requisição de 30 segundos, temperatura definida em 0.7 e instruções detalhadas | Lista numerada contendo todas as tarefas e seus respectivos prazos | Mensagem: "mã preciso... e também enviar" suggests tomorrow. But let's check: is "enviar" explicitly tomorrow? "Amanhã preciso [...] e também enviar". Yes, "" |

## 4. Falhas e limitações

### Falhas

| O que ocorreu                                                                                                                                                                   | Como foi identificado                                                                                                                                                                           | Como foi tratado                                                                                                                                                                                | Por que permanece                                                                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A aplicação retornou uma resposta inconsistente, apresentando o processamento da requisição misturando português e inglês                                                       | Durante um teste de execução com uma entrada de quatro anotações, parâmetros personalizados com valores baixos de tokens e tempo de requisição, instruções detalhadas e temperatura configurada | O parâmetro de temperatura foi removido da configuração, mantendo-se o comportamento padrão do modelo. Também foram ampliados os limites de tokens e o tempo de espera, e o prompt foi revisado | A falha foi corrigida em execução posterior, mas o comportamento deve continuar sendo verificado em testes com diferentes entradas                                                |
| Durante os testes de integração com o Google Gemini, foi identificada uma falha de timeout. A aplicação excedeu o tempo limite configurado para aguardar a resposta do serviço. | Durante a execução da aplicação e por meio do tratamento da exceção `requests.exceptions.Timeout`, que apresenta uma mensagem específica ao usuário                                             | Foi implementado o tratamento da exceção para evitar o encerramento inesperado da aplicação e informar que o tempo de espera foi excedido                                                       | O tratamento da exceção foi implementado. Entretanto, a integração real continua sujeita à disponibilidade do provedor, à conexão com a internet e ao tempo de resposta do modelo |

### Registros de execução (logs)

Foi implementado um mecanismo de registros utilizando o módulo nativo `logging` do Python. A configuração foi separada no arquivo `src/registers.py`, responsável por criar automaticamente a pasta `logs/` na raiz do projeto e gerar um arquivo individual para cada execução.

Os registros incluem eventos de início e finalização da aplicação, início do processamento, conclusão da organização e ocorrência de erros.

A implementação foi testada por meio de uma execução real da aplicação. Foi confirmada a criação automática da pasta `logs/`, a geração do arquivo `.log` e o armazenamento dos eventos esperados. O teste apresentou os seguintes registros:
```
2026-12-03 18:51:16,311 - INFO - Aplicação iniciada.
2026-12-03 18:51:32,262 - INFO - Iniciando organização da anotação.
2026-12-03 18:51:35,433 - INFO - Organização concluída com sucesso.
2026-12-03 18:51:35,435 - INFO - Execução finalizada.
```
Também foi verificado que os registros não armazenam chaves de API, credenciais, conteúdo das anotações, cabeçalhos de autenticação ou respostas completas do modelo.

A pasta `logs/` e os arquivos gerados são ignorados pelo Git por meio do `.gitignore`, permanecendo disponíveis apenas no ambiente local. A implementação não exigiu novas dependências, pois utiliza recursos da biblioteca padrão do Python.

### Limitações

- A aplicação não possui interface web ou gráfica, aplicativo móvel, autenticação de usuários, banco de dados, RAG, agentes, comparação de modelos, implantação em nuvem ou treinamento e ajuste de modelos.
- A disponibilidade e o desempenho dependem do serviço de LLM utilizado, podendo ocorrer limitações de requisições, indisponibilidade temporária e falhas de comunicação.
- A possibilidade de utilizar outros provedores depende da compatibilidade de suas APIs com a estrutura de comunicação implementada. Provedores que utilizam formatos diferentes podem exigir adaptações no código.
- A identificação de tarefas e prazos depende da interpretação do modelo, podendo ocorrer omissões ou interpretações incorretas em anotações ambíguas, muito extensas ou que referenciam algum contexto pessoal do usuário.

## ### 5. Uso de IA no desenvolvimento

| Ferramenta utilizada | Tarefa delegada                                                                      | Resultado aproveitado                                                                            | Correções ou alterações realizadas                                                                                              | Forma de verificação                                                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| ChatGPT              | Sugestões para adaptar o código e permitir a utilização de diferentes modelos de LLM | Orientações sobre a configuração do provedor e os parâmetros de comunicação                      | Adaptação das sugestões ao código do projeto, incluindo a remoção do parâmetro de temperatura e a revisão dos demais parâmetros | Testes locais e análise dos erros apresentados durante a execução                                                                                     |
| ChatGPT              | Estruturação e revisão do `README.md`                                                | Sugestões de organização do arquivo, formatação Markdown e explicações conceituais               | Adaptação às exigências do projeto, ao código implementado e às decisões técnicas tomadas durante o desenvolvimento             | Conferência com o código implementado e os requisitos da atividade                                                                                    |
| ChatGPT              | Estruturação e revisão do `RELATORIO_EXECUCAO.md`                                    | Sugestões de organização do relatório, apresentação dos testes e descrição das decisões técnicas | Adaptação às exigências do projeto e aos resultados efetivamente obtidos durante o desenvolvimento                              | Conferência com o código implementado, os testes executados e os requisitos da atividade                                                              |
| ChatGPT              | Implementação de registros de logs                                                   | Sugestões para configuração do módulo `logging` e criação dos arquivos de registro               | Adaptação da implementação ao código do projeto e configuração da pasta `logs/`                                                 | Testes de execução, verificando a criação automática da pasta, a geração dos arquivos e o armazenamento dos eventos corretamente, sem dados sensíveis |

### Documentações consultadas
- [Docs - Gemini API | Google AI Studio](https://aistudio.google.com/docs).
- [Gemini 3.8 Flash - Gemini API | Google AI Studio](https://aistudio.google.com/docs/models/gemini-3.8-flash).
- [Gemini 3.5 Flash-Lite - Gemini API | Google AI Studio](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite).

## 6. Reflexão final

- **Principal aprendizado:** compreender como integrar um LLM a uma aplicação Python por meio de uma API, considerando que essa foi minha primeira experiência implementando esse tipo de comunicação.
- **Competência mais desenvolvida:** capacidade de julgamento, avaliação e pesquisa. Essas habilidades foram importantes para tomar decisões durante o desenvolvimento, investigar problemas e buscar soluções que respeitassem a organização do código e as limitações dos provedores.
- **Aspecto que ainda precisa ser aprimorado:** ampliar a compatibilidade com modelos de diferentes provedores e otimizar o funcionamento da aplicação, buscando reduzir o tempo de resposta e o consumo de tokens sem comprometer a qualidade da organização das tarefas.