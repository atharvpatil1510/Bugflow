<<<<<<< HEAD

import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="Bugflow",
        user="postgres",
        password="3041",
        port="5432"
    )
=======

import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="Bugflow",
        user="postgres",
        password="3041",
        port="5432"
    )
>>>>>>> f94d435ac443bb5084d22019af6ec8ef9e9306bc
