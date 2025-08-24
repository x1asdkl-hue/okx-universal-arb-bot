import logging, sys
def get_logger(name:str, level=logging.INFO):
  logger=logging.getLogger(name)
  if logger.handlers:return logger
  logger.setLevel(level)
  fh=logging.StreamHandler(sys.stdout)
  fmt=logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
  fh.setFormatter(fmt); fh.setLevel(level)
  logger.addHandler(fh)
  return logger
