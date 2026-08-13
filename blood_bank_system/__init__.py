"""Project package initialization."""

import pymysql

# Let Django's MySQL backend use the pure-Python PyMySQL driver.
pymysql.install_as_MySQLdb()
