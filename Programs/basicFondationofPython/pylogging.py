import os
import logging
os.system("cls")

logging.basicConfig(level= logging.INFO, format='%(levelname)s-%(message)s')
logging.info("This is an info message")
logging.warning("This is an warning message")

print("\nLogging level")
logger  = logging.getLogger("MyApp")
# DEBUG: level 10
logging.basicConfig(level=logging.INFO)
logger.debug("This is an info message\n")

# INFO: level 20
logging.basicConfig(level=logging.INFO)
logger.info("This is an info message\n")

# WARNING: level 30
logging.basicConfig(level=logging.WARNING)
logger.warning("This is an warning message\n")

# ERROR: level 40
logging.basicConfig(level=logging.ERROR)
logger.error("This is an warning message\n")

# CRITICAL: level 50
logging.basicConfig(level=logging.CRITICAL)
logger.critical("This is an warning message\n")

print("Logging Configuration")
#with console
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s:%(levelname)s:%(name)s:%(message)s', datefmt= '%Y:%d:%m %H:%M')
logger  = logging.getLogger("MyApp")

# DEBUG: level 10
logger.info("This is an info message\n")
logger.warning("This is an info message\n")

# With file
logging.basicConfig(level=logging.DEBUG, 
                    format='%(asctime)s:%(levelname)s:%(name)s:%(lineno)s:%(message)s', 
                    datefmt= '%Y:%D:%M %H:%M:%S', 
                    filename= '././Files/logging.txt', 
                    filemode= "a")
logger  = logging.getLogger("MyApp")

# DEBUG: level 10
logger.info("This is an info message\n")
logger.warning("This is an info message\n")

print("\nloggin with exception handling")
logging.basicConfig(filename="././Files/app.log", level= logging.INFO, format='%(asctime)s:%(levelname)s:%(name)s:%(lineno)s:%(message)s')
logger = logging.getLogger(__name__)

def divide(a,b):
  try:
    message = a,"/",b,"=",a/b
    logging.info(message)
    print(a/b)
  except ZeroDivisionError as e:
    logging.exception("this is zerodivision error")
divide(10,10)
divide(10,0)

