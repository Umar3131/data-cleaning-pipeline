from src.logger import setup_logger


def test_log_file_created(tmp_path):
    logger = setup_logger(tmp_path)

    try:
        logger.info("Pipeline test message")

        log_path = tmp_path / "pipeline.log"

        assert log_path.is_file()

        content = log_path.read_text(
            encoding="utf-8"
        )

        assert "Pipeline test message" in content

    finally:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()


def test_no_duplicate_handlers(tmp_path):
    logger = setup_logger(tmp_path)
    logger = setup_logger(tmp_path)

    try:
        assert len(logger.handlers) == 2

    finally:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()