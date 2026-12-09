"""Aggregated 100-question batch banks for Java, Python, SQL, and PostgreSQL."""

from app.interview_bank.java_100 import JAVA_GUIDES
from app.interview_bank.python_100 import PYTHON_GUIDES
from app.interview_bank.sql_100 import SQL_GUIDES
from app.interview_bank.postgresql_100 import POSTGRESQL_GUIDES

ALL_BATCH_GUIDES = JAVA_GUIDES + PYTHON_GUIDES + SQL_GUIDES + POSTGRESQL_GUIDES
