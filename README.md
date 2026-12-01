# Laboratório Flask + MySQL para SI e ADS

## Iniciar
Com Docker e o plugin Compose instalados, extraia o ZIP, abra o terminal na pasta que contém compose.yaml e execute:

    docker compose up --build

Abra http://127.0.0.1:5000 após o MySQL inicializar. A primeira execução baixa as imagens e dependências. Para encerrar, use Ctrl+C e depois `docker compose down`. A aplicação consulta o MySQL com uma conta que só pode ler a tabela cursos. O banco fica na rede interna do Compose.

## Atividade 1 · O apóstrofo faz parte do nome (10 min)

1. Busque Banco de Dados. A turma deve encontrar o curso 1. Procure Oficina D'Ávila, com apóstrofo reto. A consulta deve retornar o curso 3. Pesquise Física e observe o resultado vazio.
2. Abra app.py e localize três operações: remoção de espaços nas extremidades e normalização Unicode, verificação de tamanho e caracteres, e envio da instrução preparada com seu parâmetro. Digite um nome entre espaços para observar a primeira operação.
3. Pergunte o que aconteceria com o nome da oficina se a aplicação removesse toda pontuação. A busca perderia uma parte legítima do nome. Discuta onde surgiria a injeção SQL se a aplicação montasse o texto da instrução concatenando a entrada: os caracteres do usuário passariam a participar da análise da sintaxe.
4. Mostre cursor(prepared=True) e cursor.execute(SQL, (nome,)). O conector prepara a estrutura com um marcador e vincula a ele o nome inteiro. As regras de tamanho e formato cuidam da qualidade da entrada. A vinculação preserva a estrutura do comando.

## Atividade 2 · O que um dump revela? (8 min)

O arquivo dump.csv é uma exportação sintética preparada para a aula. Abra-o antes de revelar as candidatas na tela. As contas são fictícias e a função é aritmética de brinquedo. Para LUA, os códigos 76, 85 e 65 somam 226, que deixa resto 5 na divisão por 17. Peça aos alunos para calcular MAR e RAM.

Confira no navegador ou rode, mesmo sem Docker, `python3 fichas.py`. A primeira linha admite LUA no dicionário fornecido. A segunda admite MAR e RAM, pois reordenar as letras preserva a soma. A terceira fica sem candidata. Uma correspondência identifica uma possibilidade dentro do conjunto pesquisado. A comparação calcula a marca de cada candidata, sem inverter a função.

## Atividade 3 · Uma rainbow table no papel (7 min)

Numere as fichas de 0 a 4 na ordem LUA, MAR, SOL, RIO, RAM. Mantenha a mesma função de marca H. A redução da coluna zero escolhe a ficha de índice h mod 5. A da coluna um escolhe a de índice (h + 1) mod 5. Cada redução transforma uma marca em outra ficha para continuar a cadeia.

| Início | H | Redução 0 | H | Redução 1 (fim) |
|---|---:|---|---:|---|
| MAR | 3 | RIO | 13 | RAM |
| SOL | 0 | LUA | 5 | MAR |

Cubra as três colunas centrais e deixe apenas os pares de extremos visíveis. Dada a marca 13, suponha que ela esteja na última coluna de marcas. A redução 1 leva a RAM. Localize a linha com esse fim e refaça a cadeia a partir de MAR. A turma reencontra 13 ao calcular H(RIO). Para outras marcas, pode ser preciso testar mais de uma posição e conferir a cadeia. Uma tabela pequena cobre apenas parte das possibilidades.

Na atividade 2, o programa percorre o dicionário a cada registro. Na atividade 3, a tabela guarda extremos de cadeias pré-calculadas e exige recomputação na consulta. As reduções variam conforme a coluna. Para encerrar, pergunte por que um salt aleatório por credencial dificulta reaproveitar a mesma pré-computação entre contas. Em um sistema de autenticação, use uma função própria para senhas, como Argon2id, com salt individual.

## Leituras
- OWASP, SQL Injection Prevention Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP, Password Storage Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
