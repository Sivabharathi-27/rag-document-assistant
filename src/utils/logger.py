import logging
import sys

def setup_logger(name: str = "rag_assistant") -> logging.Logger:
    """
    Configures and returns a standard logger instance for application-wide logging.
    
    Input:
        name (str): The module or component name for the logger.
    Output:
        logging.Logger: Configured logger instance.
    Purpose:
        To provide clean, consistent stdout logging across all modules.
    """
    logger = logging.getLogger(name)
    
    # Avoid adding handlers multiple times if setup_logger is called repeatedly
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # Formatter: [Timestamp] [LogLevel] [LoggerName]: Message
        formatter = logging.formatters = logging.Formatter(
            fmt="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
        # Stream handler (console output)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
    return logger