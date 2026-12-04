# TrendsIA P0 - Organizador de Anotações com LLM
Projeto P0 - Primeiro fluxo com LLM referente ao programa de capacitação Trends IA.

Aplicação de linha de comando, escrita em Python, que recebe uma anotação livre e usa um modelo de linguagem (LLM) para transformá-la em uma lista numerada de tarefas com seus respectivos prazos.

## Problema escolhido
Uma pessoa que faz anotações rápidas ao longo do dia, em uma reunião, no celular, ou mesmo em um caderno, precisa transformar esse texto solto em uma lista organizada de tarefas com prazos, porque atualmente relê a anotação, separa manualmente cada item e frequentemente esquece informações mencionados no meio das frases.

## Público-alvo
Pessoas que usam anotações em texto para registrar tarefas e possuem dificuldade em organiza-las de modo padronizado.

## Por que usar um LLM
A tarefa envolve interpretação de linguagem natural:
- as tarefas aparecem em frases diferentes, às vezes na mesma linha;
- os prazos são expressos de formas variadas ("amanhã", "sexta", "até dia 20", "sem prazo");
- a redação é informal e não segue um formato fixo.

Uma solução baseada apenas em regras, por exemplo, dividir o texto por pontos ou palavras-chave, falharia em anotações com itens encadeados, negações ou prazos implícitos. O LLM consegue identificar os itens e normalizar a saída no formato solicitado. A resposta é ainda limitada por um prompt com formato obrigatório, que reduz a variação da saída e evita invenção de informações.

## Funcionamento da solução

### Estrutura do projeto:
```
TrendsIA-P0/
├── README.md                 # Documentação, instalação e utilização do projeto
├── RELATORIO_EXECUCAO.md     # Relatório de desenvolvimento, decisões e testes
├── requirements.txt          # Dependências Python do projeto
├── .env.example              # Modelo das variáveis de ambiente necessárias
├── .gitignore                # Arquivos e pastas ignorados pelo Git
│
├── src/                      # Código-fonte da aplicação
│   ├── __init__.py           # Identifica src como pacote Python
│   ├── config.py              # Carrega e valida as configurações
│   ├── llm_client.py          # Realiza a comunicação HTTP com o LLM
│   ├── main.py                # Ponto de entrada e interação com o usuário
│   ├── organizer.py           # Coordena a organização das anotações
│   ├── prompt.py              # Define as instruções enviadas ao modelo
│   └── registers.py           # Configura e gerencia os registros de execução
│
├── tests/                     # Testes automatizados
│   ├── test_config.py         # Testa o carregamento e a validação das configurações
│   ├── test_llm_client.py     # Testa a comunicação e o tratamento de respostas do LLM
│   └── test_organizer.py      # Testa a validação e a organização das anotações
│
└── logs/                      # Registros locais, criados automaticamente e ignorados pelo Git
```
> A pasta `logs/` pode não aparecer ao clonar o repositório, pois ela não é versionada. Ela será criada automaticamente na primeira execução.
### O fluxo implementado é:
1. **Captura da entrada** - `main()` recebe a anotação digitada pelo usuário no terminal.
2. **Validação da entrada** - verifica se a anotação está vazia ou contém apenas espaços em branco.
3. **Carregamento e validação da configuração** - `load_config()`, em `config.py`, carrega as variáveis de ambiente e verifica se os parâmetros necessários estão configurados corretamente.
4. **Preparação do prompt** - `build_prompt()`, em `prompt.py`, fornece as instruções que orientam o modelo na identificação e organização das tarefas.
5. **Processamento da anotação** - `organize_note()`, em `organizer.py`, coordena o processamento da entrada e a chamada ao modelo.
6. **Comunicação com o LLM** - `call_llm()`, em `llm_client.py`, prepara e envia a requisição HTTP ao provedor e processa a resposta recebida.
7. **Apresentação do resultado** - `main()` exibe a lista organizada no terminal.
8. **Registro da execução** - `configure_logging()`, em `registers.py`, configura os registros e armazena os eventos da aplicação em arquivos locais.

A aplicação também realiza o tratamento de erros relacionados às configurações, credenciais, comunicação com a API, indisponibilidade do serviço e respostas inválidas.

## Limites do Projeto
- A aplicação funciona exclusivamente via terminal e não possui interface gráfica, banco de dados ou recursos como RAG e agentes.
- Seu funcionamento depende da disponibilidade e do desempenho do provedor de LLM.

## Instalação
Os comandos abaixo foram escritos para **PowerShell no Windows**. Em Linux ou macOS, troque a ativação do ambiente virtual por `source .venv/bin/activate`.

1. Clone o repositório e entre na pasta:
```powershell
git clone <URL-DO-REPOSITORIO>
cd TrendsIA-P0
```
2. Crie e ative um ambiente virtual:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
3. Instale as dependências:
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. Crie o arquivo de configuração local a partir do modelo:
```powershell
Copy-Item .env.example .env
```
5. Edite o `.env` e preencha `LLM_API_KEY` conforme a seção seguinte.

## Configuração do acesso ao LLM

A aplicação utiliza uma interface de comunicação baseada em requisições HTTP, realizada com a biblioteca requests, para acessar um modelo de linguagem.

A configuração inicial utiliza o Google Gemini, por meio do endpoint compatível com a API OpenAI: https://generativelanguage.googleapis.com/v1beta/openai/

A comunicação é realizada diretamente por requisições HTTP, sem utilizar um SDK específico do provedor. Entretanto, a estrutura do projeto utiliza configurações genéricas, permitindo adaptar a comunicação para outros provedores que ofereçam uma interface compatível ou mediante ajustes no módulo llm_client.py.

### Obtenção da chave
1. Acesse o [Google AI Studio](https://aistudio.google.com/app/apikey) com uma conta Google.
2. Crie uma chave de API.
3. Copie a chave e cole no arquivo `.env`, na variável `LLM_API_KEY`.

>A chave **não deve** ser escrita no código, em prints, em commits ou em issues. O arquivo `.env` já está listado no `.gitignore`.

### Variáveis de ambiente

| Variável           | Obrigatória | Padrão no código    | Descrição                                                                                                         |
| ------------------ | ----------- | ------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `LLM_API_BASE_URL` | sim         | -                   | URL base do provedor (ex.: `https://generativelanguage.googleapis.com/v1beta/openai/`)                            |
| `LLM_API_PATH`     | não         | `/chat/completions` | Caminho do endpoint de chat                                                                                       |
| `LLM_API_KEY`      | sim         | -                   | chave de API do provedor                                                                                          |
| `LLM_MODEL`        | sim         | -                   | identificador do modelo disponível na sua conta (o `.env.example` traz um valor de exemplo; ajuste se necessário) |
| `LLM_MAX_TOKENS`   | não         | `2048`              | limite máximo de tokens da resposta                                                                               |
| `LLM_TIMEOUT`      | não         | `60`                | tempo máximo de espera pela resposta, em segundos                                                                 |

Exemplo de `.env` preenchido:
```dotenv
LLM_API_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_API_PATH=/chat/completions
LLM_API_KEY=sua_chave_aqui
LLM_MODEL=gemini-3.5-flash

LLM_MAX_TOKENS=2048
LLM_TIMEOUT=60
```

>O valor de `LLM_MODEL` precisa ser um modelo habilitado para a sua chave. Consulte a documentação do Google Gemini para a lista atualizada de modelos.
### Utilização de outros provedores

A aplicação pode ser adaptada para outros provedores que disponibilizem uma API compatível com o formato OpenAI Chat Completions.

Algumas alternativas são:
- **Ollama**: [https://ollama.com/](https://ollama.com/)
- **Groq**: [https://groq.com/](https://groq.com/)
- **DeepSeek**: [https://www.deepseek.com/](https://www.deepseek.com/)
- **OpenRouter**: [https://openrouter.ai/](https://openrouter.ai/)
- **Together AI**: [https://www.together.ai/](https://www.together.ai/)
- **Mistral AI**: [https://mistral.ai/](https://mistral.ai/)
- **Fireworks AI**: [https://fireworks.ai/](https://fireworks.ai/)

Para utilizar outro provedor, geralmente basta atualizar as variáveis de ambiente:
```dotenv
LLM_API_BASE_URL=https://endereco-do-provedor/v1
LLM_API_PATH=/chat/completions
LLM_API_KEY=sua_chave
LLM_MODEL=nome_do_modelo
```
Os endereços e identificadores dos modelos devem ser consultados na documentação oficial de cada serviço.

**Importante:** a possibilidade de utilizar outro provedor sem modificar o código depende da compatibilidade entre os formatos de requisição e resposta. Caso existam diferenças, poderão ser necessários ajustes no módulo `llm_client.py`.
## Execução

Com o ambiente virtual ativado e o `.env` configurado:
```powershell
python -m src.main
```
O programa exibe:
```text
ORGANIZADOR DE ANOTAÇÕES

Digite sua anotação:
```
Digite a anotação e pressione Enter. O resultado é impresso logo abaixo.

## Registros de execução (logs)

A aplicação utiliza o módulo nativo `logging` do Python para registrar os principais eventos de execução.

A configuração é realizada em `registers.py`, que cria automaticamente a pasta `logs/` na raiz do projeto e gera um arquivo exclusivo para cada execução, identificado pela data e hora.

São registrados eventos como:
- Início da aplicação;
- Início do processamento da anotação;
- Conclusão bem-sucedida da organização;
- Ocorrência de erros durante a execução;
- Finalização do programa.

Os registros são armazenados em arquivos `.log`, sem serem exibidos no terminal. Para proteger informações sensíveis, não são armazenados chaves de API, credenciais, conteúdo das anotações, cabeçalhos de autenticação ou respostas completas do modelo.

A pasta `logs/` e os arquivos `.log` estão listados no `.gitignore`, evitando que os registros locais sejam enviados ao repositório.
### Verificação dos registros

A implementação foi testada por meio da execução da aplicação. Foi verificada a criação automática da pasta `logs/`, a geração do arquivo de registro e o armazenamento dos eventos esperados.

Exemplo de registro de uma execução bem-sucedida:
```log
2026-12-03 18:51:16,311 - INFO - Aplicação iniciada.
2026-12-03 18:51:32,262 - INFO - Iniciando organização da anotação.
2026-12-03 18:51:35,433 - INFO - Organização concluída com sucesso.
2026-12-03 18:51:35,435 - INFO - Execução finalizada.
```
A verificação também confirmou que o registro não apresenta chaves de API, credenciais ou conteúdo da anotação utilizada.

A implementação não exigiu novas dependências, pois utiliza recursos da biblioteca padrão do Python.
## Exemplos de entrada e saída

> Os exemplos abaixo são **ilustrativos do formato esperado**. A resposta exata pode variar conforme o modelo e a versão configurada.

### Exemplo 1 - anotação com prazos
Entrada:
```text
Preciso pagar a conta de luz até dia 10. Reunião com o cliente na terça às 14h. Comprar presente de aniversário da Ana.
```
Saída esperada:
```text
1. Tarefa: Pagar a conta de luz
   Prazo: Até dia 10

2. Tarefa: Reunião com o cliente
   Prazo: Terça às 14h

3. Tarefa: Comprar presente de aniversário da Ana
   Prazo: Não definido
```
### Exemplo 2 - anotação sem prazos
Entrada:
```text
revisar o contrato, responder os e-mails pendentes e atualizar o currículo
```
Saída esperada:
```text
1. Tarefa: Revisar o contrato
   Prazo: Não definido

2. Tarefa: Responder os e-mails pendentes
   Prazo: Não definido

3. Tarefa: Atualizar o currículo
   Prazo: Não definido
```
### Exemplo 3 - entrada vazia
Entrada: pressionar Enter sem digitar nada.
Saída:
```text
Erro: A anotação não pode estar vazia.
```
Nesse caso nenhuma chamada ao LLM é realizada.
## Testes: reais e simulados

### Testes simulados

Os testes automatizados foram desenvolvidos utilizando a biblioteca `pytest`. As chamadas ao serviço LLM são simuladas, permitindo verificar o comportamento da aplicação sem realizar requisições reais à API ou consumir créditos. Esses testes não dependem de conexão com a internet nem de uma chave de API válida.

São verificadas situações como:
- Carregamento correto das configurações;
- Ausência de credenciais e URL;
- Parâmetros numéricos inválidos;
- Anotações vazias ou contendo apenas espaços;
- Credenciais inválidas ou acesso não autorizado;
- Limite de solicitações atingido;
- Indisponibilidade do modelo;
- Timeout e falhas de conexão;
- Respostas vazias ou em formato inesperado;
- Processamento de respostas válidas.

| Arquivo              | Testes | O que é verificado                                    |
| -------------------- | ------ | ----------------------------------------------------- |
| `test_config.py`     | 5      | Carregamento e validação das configurações            |
| `test_llm_client.py` | 9      | Credenciais, erros HTTP, timeout, conexão e respostas |
| `test_organizer.py`  | 3      | Validação da anotação e organização das tarefas       |
| **Total**            | **17** |                                                       |

**Resultado:** 17 testes automatizados executados com sucesso.
```powershell
tests/test_config.py::test_load_valid_config PASSED                                                                                                                                                [  5%]
tests/test_config.py::test_missing_credential PASSED                                                                                                                                               [ 11%]
tests/test_config.py::test_missing_url PASSED                                                                                                                                                      [ 17%]
tests/test_config.py::test_invalid_max_tokens PASSED                                                                                                                                               [ 23%]
tests/test_config.py::test_negative_timeout PASSED                                                                                                                                                 [ 29%]
tests/test_llm_client.py::test_invalid_credential PASSED                                                                                                                                           [ 35%]
tests/test_llm_client.py::test_unauthorized_access PASSED                                                                                                                                          [ 41%]
tests/test_llm_client.py::test_model_unavailable PASSED                                                                                                                                            [ 47%]
tests/test_llm_client.py::test_request_limit PASSED                                                                                                                                                [ 52%]
tests/test_llm_client.py::test_timeout PASSED                                                                                                                                                      [ 58%]
tests/test_llm_client.py::test_connection_failure PASSED                                                                                                                                           [ 64%]
tests/test_llm_client.py::test_empty_response PASSED                                                                                                                                               [ 70%]
tests/test_llm_client.py::test_response_in_unexpected_format PASSED                                                                                                                                [ 76%]
tests/test_llm_client.py::test_valid_response PASSED                                                                                                                                               [ 82%]
tests/test_organizer.py::test_empty_note PASSED                                                                                                                                                    [ 88%]
tests/test_organizer.py::test_note_with_spaces PASSED                                                                                                                                              [ 94%]
tests/test_organizer.py::test_organize_valid_note PASSED                                                                                                                                           [100%]

========================================================================================== 17 passed in 0.33s ===========================================================================================
```

Para executar todos os testes:
```powershell
python -m pytest -v
```
Para executar apenas um arquivo:
```powershell
python -m pytest tests/test_config.py -v
```
Para executar um teste específico:
```powershell
python -m pytest tests/test_llm_client.py::test_invalid_credential -v
```
### Testes reais 

Os testes de integração foram realizados manualmente durante o desenvolvimento, utilizando uma chave de API configurada no arquivo `.env`.

Diferentemente dos testes simulados, essas execuções realizam requisições HTTP reais ao Google Gemini e dependem da disponibilidade do serviço.

| Teste                                              | Situação                                                                                                                               | Resultado esperado                                                 | Resultado obtido                                                                                                                                              |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Conexão com o provedor                             | Chamada ao endpoint do Gemini                                                                                                          | Resposta HTTP 200 com conteúdo                                     | Conexão validada em execução anterior (commit `6007e63`). Posteriormente, a comunicação foi adaptada para requisições HTTP com `requests` (commit `c75a496`). |
| Fluxo de sucesso                                   | Anotação contendo duas ou mais tarefas e prazos                                                                                        | Lista numerada com os campos `Tarefa` e `Prazo`                    | Resposta obtida no formato solicitado em execução anterior.                                                                                                   |
| Entrada vazia                                      | Pressionar Enter sem informar texto                                                                                                    | Mensagem de erro sem chamada ao LLM                                | Mensagem de validação exibida, sem requisição à API.                                                                                                          |
| Timeout                                            | Solicitação que excede o tempo limite configurado                                                                                      | Mensagem informando que o tempo limite foi excedido                | Mensagem: "A solicitação excedeu o tempo limite de espera."                                                                                                   |
| Modelo sobrecarregado                              | Requisição realizada enquanto o modelo está temporariamente indisponível                                                               | Mensagem informando a indisponibilidade temporária                 | Mensagem: "O modelo está temporariamente sobrecarregado. Tente novamente em alguns instantes."                                                                |
| Modelo inexistente                                 | Configuração com identificador de modelo incorreto: `LLM_MODEL=-3.5-flash`                                                             | Mensagem indicando modelo ou endereço não encontrado               | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                    |
| Caminho incorreto                                  | Configuração com caminho de API incorreto: `LLM_API_PATH=/chat/completions/oi`                                                         | Mensagem indicando modelo ou endereço não encontrado               | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                    |
| Entrada contendo apenas espaços                    | Inserção de caracteres de espaço, sem texto válido                                                                                     | Mensagem de validação sem chamada ao LLM                           | Mensagem: "A anotação não pode estar vazia."                                                                                                                  |
| Anotação contendo quatro tarefas e prazos variados | Requisição realizada com os parâmetros de geração e tempo de espera utilizados na configuração de teste, além de instruções detalhadas | Lista numerada contendo todas as tarefas e seus respectivos prazos | Resposta incompleta e inconsistente, com trechos desconexos. Não foi possível validar a organização correta das quatro tarefas nessa execução.                |

## Limitações conhecidas
- A utilização de outros provedores depende da compatibilidade de suas APIs, podendo exigir adaptações no código.
- A identificação de tarefas e prazos pode apresentar omissões ou interpretações incorretas, especialmente em anotações ambíguas ou que dependam de contexto pessoal.

## Link para o vídeo
[Organizador de Anotações com LLM, TrendsIA P0 - Mariana Santos](https://youtu.be/8gDNu0iQzIU)

---
Projeto desenvolvido para o programa de capacitação **Trends IA**, por _Mariana Rafaela dos Santos Silva_.
