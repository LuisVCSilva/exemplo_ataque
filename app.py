from contextlib import closing
import unicodedata

from flask import Flask, render_template, request
import mysql.connector

from fichas import FICHAS, comparar

app = Flask(__name__)
SQL = "SELECT id, nome FROM cursos WHERE nome = %s ORDER BY id"


@app.get("/")
def aula():
    bruto = request.args.get("nome")
    nome = unicodedata.normalize("NFC", bruto.strip()) if bruto is not None else ""
    cursos = []
    erro = ""
    status = 200
    if bruto is not None:
        if not 1 <= len(nome) <= 80 or not nome.isprintable():
            erro, status = "Informe um nome de 1 a 80 caracteres imprimíveis.", 400
        else:
            try:
                with closing(mysql.connector.connect(host="db", user="leitor",
                             password="aula_local", database="aula",
                             connection_timeout=4)) as banco:
                    with closing(banco.cursor(prepared=True)) as cursor:
                        cursor.execute(SQL, (nome,))
                        cursos = cursor.fetchall()
            except mysql.connector.Error:
                app.logger.exception("Falha na consulta do catálogo")
                erro, status = "Catálogo indisponível. Tente novamente.", 503
    return render_template("aula.html", nome=nome, consultou=bruto is not None,
                           sql=SQL, cursos=cursos, erro=erro, fichas=FICHAS,
                           dump=list(comparar())), status
