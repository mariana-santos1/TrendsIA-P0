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
└── TrendsIA-P0
    ├── README.md
    ├── requirements.txt
    ├── .env.example
    ├── src/
    │   ├── __init__.py
    │   ├── config.py
    │   ├── llm_client.py
    │   ├── main.py
    │   ├── organizer.py
    │   └── prompt.py
    └── tests/
        ├── test_config.py
        ├── test_llm_client.py
        └── test_organizer.py

```
### O fluxo implementado é:
1. **Captura da entrada** - `main()` recebe a anotação digitada pelo usuário no terminal.
2. **Validação da entrada** - verifica se a anotação está vazia ou contém apenas espaços em branco.
3. **Carregamento e validação da configuração** - `load_config()`, em `config.py`, carrega as variáveis de ambiente e verifica se os parâmetros necessários estão configurados corretamente.
4. **Preparação do prompt** - `build_prompt()`, em `prompt.py`, fornece as instruções que orientam o modelo na identificação e organização das tarefas.
5. **Processamento da anotação** - `organize_note()`, em `organizer.py`, coordena o processamento da entrada e a chamada ao modelo.
6. **Comunicação com o LLM** - `call_llm()`, em `llm_client.py`, prepara e envia a requisição HTTP ao provedor e processa a resposta recebida.
7. **Apresentação do resultado** - `main()` exibe a lista organizada no terminal.

A aplicação também realiza o tratamento de erros relacionados às configurações, credenciais, comunicação com a API, indisponibilidade do serviço e respostas inválidas.

## Limites do projeto
Não possui interface web ou gráfica, aplicativo móvel, autenticação de usuários, banco de dados, RAG, agentes, comparação de modelos, implantação em nuvem e treinamento/ajuste de modelos.

A disponibilidade e o desempenho da aplicação dependem do serviço LLM utilizado, podendo ocorrer limitações de requisições, indisponibilidade temporária ou falhas de comunicação.

## Instalação
Os comandos abaixo foram escritos para **PowerShell no Windows**. Em Linux ou macOS, troque a ativação do ambiente virtual por `source .venv/bin/activate`.

1. Clone o repositório e entre na pasta:
```powershel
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

## Exemplos de entrada e saída

> Os exemplos abaixo são **ilustrativos do formato esperado**. A resposta exata pode variar conforme o modelo e a versão configurada.

### Exemplo 1 — anotação com prazos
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
### Exemplo 2 — anotação sem prazos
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
### Exemplo 3 — entrada vazia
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

**Resultado:** 17 testes automatizados executados com sucesso.
```powershel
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
```powershel
python -m pytest -v
```
Para executar apenas um arquivo:
```powershel
python -m pytest tests/test_config.py -v
```
Para executar um teste específico:
```powershel
python -m pytest tests/test_llm_client.py::test_invalid_credential -v
```
### Testes reais 

Os testes de integração foram realizados manualmente durante o desenvolvimento, utilizando uma chave de API configurada no arquivo `.env`.

Diferentemente dos testes simulados, essas execuções realizam requisições HTTP reais ao Google Gemini e dependem da disponibilidade do serviço.

| Teste                           | Situação                                                                                       | Resultado esperado                                   | Resultado obtido                                                                                                                                              |
| :------------------------------ | :--------------------------------------------------------------------------------------------- | :--------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Conexão com o provedor          | Chamada ao endpoint do Gemini                                                                  | Resposta HTTP 200 com conteúdo                       | Conexão validada em execução anterior (commit `6007e63`); posteriormente, a comunicação foi adaptada para requisições HTTP com `requests` (commit `c75a496`). |
| Fluxo de sucesso                | Anotação com duas ou mais tarefas e prazos                                                     | Lista numerada com `Tarefa` e `Prazo`                | Resposta obtida no formato solicitado.                                                                                                                        |
| Entrada vazia                   | Enter sem texto                                                                                | Mensagem de erro sem chamada ao LLM                  | Mensagem de validação exibida, sem requisição à API.                                                                                                          |
| Timeout                         | Solicitação que excede o tempo limite configurado                                              | Mensagem informando o tempo limite excedido          | Mensagem: "A solicitação excedeu o tempo limite de espera."                                                                                                   |
| Modelo sobrecarregado           | Requisição realizada enquanto o modelo está temporariamente indisponível                       | Mensagem informando a sobrecarga do modelo           | Mensagem: "O modelo está temporariamente sobrecarregado. Tente novamente em alguns instantes."                                                                |
| Modelo inexistente              | Configuração com identificador de modelo incorreto `LLM_MODEL=-3.5-flash`                      | Mensagem indicando modelo ou endereço não encontrado | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                    |
| Caminho incorreto               | Configuração com identificador de caminho de API incorreto `LLM_API_PATH=/chat/completions/oi` | Mensagem indicando modelo ou endereço não encontrado | Mensagem: "Modelo ou endereço não encontrado. Verifique as configurações."                                                                                    |
| Entrada contendo apenas espaços | Inserção de caracteres de espaço, sem texto válido                                             | Mensagem de validação sem chamada ao LLM             | Mensagem: "A anotação não pode estar vazia."                                                                                                                  |

Projeto desenvolvido para o programa de capacitação **Trends IA**.