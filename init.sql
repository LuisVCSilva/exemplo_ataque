USE aula;
CREATE TABLE cursos (id INT PRIMARY KEY, nome VARCHAR(80) NOT NULL);
INSERT INTO cursos VALUES (1,'Banco de Dados'), (2,'Segurança da Informação'), (3,'Oficina D''Ávila');
CREATE USER 'leitor'@'%' IDENTIFIED BY 'aula_local';
GRANT SELECT ON aula.cursos TO 'leitor'@'%';
