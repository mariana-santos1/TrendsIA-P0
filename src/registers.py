import logging
from datetime import datetime
from pathlib import Path


def configure_logging():
    """Configura os registros de execução da aplicação."""

    # Define a pasta raiz do projeto e o diretório dos logs
    project_dir = Path(__file__).resolve().parents[1]
    log_dir = project_dir / "logs"

    # Cria a pasta caso ela ainda não exista
    log_dir.mkdir(parents=True, exist_ok=True)

    # Cria um arquivo exclusivo para cada execução
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")
    log_file = log_dir / f"execution_{timestamp}.log"

    # Configura o logger da aplicação
    logger = logging.getLogger("trendsia")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Define o formato das mensagens
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    # Salva os registros no arquivo
    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
