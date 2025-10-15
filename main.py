#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import oracledb
import logging
from datetime import datetime
import os
import glob
import traceback


# In[2]:


# ==================== CONFIGURATION ====================
DESTINATION_TABLE = "TH40190043.CP_STG_INBD_TSF_FILE"
INPUT_DIR = f"tmp/sim-bol-inbound/"

DB_USERNAME = "TH40190043"
DB_PASSWORD = "yG#5kA*1p2"
DB_HOST = "10.1.60.9"
DB_PORT = "1521"
DB_SERVICE = "prdsimt1_srv.global.lotuss.org"

PROCEDURE_NAME = "cp_interim_load_bol_file_from_dc"

logging.basicConfig(
    level=logging.DEBUG,  # or INFO for less verbosity
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("insert_debug.log"),  # write to file
        logging.StreamHandler()                   # and console
    ]
)
# =======================================================
def to_null(value):
    """Convert NaN or missing values to None for database insertion."""
    return None if pd.isna(value) else value

def parse_date_safe(date_str):
    if pd.isna(date_str):
        return None
    for fmt in ("%d-%b-%y %H:%M:%S", "%d-%b-%y %H.%M.%S"):
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    logging.warning(f"Unrecognized date format: {date_str}")
    return None

def main():
    """Main function"""
    logging.info("Hello WORLD !!!!")

if __name__ == "__main__":
    main()