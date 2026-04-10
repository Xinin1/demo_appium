import logging
import os
import sys
from logging.handlers import TimedRotatingFileHandler


def get_logger(name):
    #在根目录下创建logs日志目录，如果有则不创建
    demo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logs_dir = os.path.join(demo_dir, 'logs')
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir, exist_ok=True)
    #创建日志文件路径
    log_file = os.path.join(logs_dir, 'app.log')
    #创建日志对象，设置级别
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    #防止重复添加handler
    if logger.hasHandlers():
        return logger
    #使用TimedRotatingFileHandler函数进行日志管理
    handler = TimedRotatingFileHandler(log_file, when='midnight', interval=1, backupCount=7,encoding='utf-8')
    #设置日志格式
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    logging.basicConfig(level=logging.DEBUG, stream=sys.stdout, format='%(levelname)s: %(message)s')
    handler.setFormatter(formatter)
    #将处理器添加到logger
    logger.addHandler(handler)
    return logger






