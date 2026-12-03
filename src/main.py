from src.organizer import organize_note
from src.registers import configure_logging

def main():
    logger = configure_logging()

    logger.info("Aplicação iniciada.")

    print("ORGANIZADOR DE ANOTAÇÕES")

    note = input("\nDigite sua anotação:\n")

    try:
        logger.info("Iniciando organização da anotação.")

        result = organize_note(note)

        logger.info("Organização concluída com sucesso.")

        print("\nANOTAÇÃO ORGANIZADA:")
        print(result)

    except ValueError as error:
        logger.warning(
            "Entrada ou configuração inválida. Tipo: %s",
            type(error).__name__
        )
        print(f"\nErro: {error}")

    except RuntimeError as error:
        logger.error(
            "Falha durante o processamento. Tipo: %s",
            type(error).__name__
        )
        print(f"\nErro: {error}")

    except Exception as error:
        logger.error(
            "Erro inesperado durante a execução. Tipo: %s",
            type(error).__name__
        )
        print("\nErro inesperado durante a execução.")

    finally:
        logger.info("Execução finalizada.")

if __name__ == "__main__":
    main()
