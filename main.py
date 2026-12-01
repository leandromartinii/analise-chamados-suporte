
import csv
import os
import psycopg
from datetime import date, datetime
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# 1. LEITURA DO ARQUIVO CSV
# ==========================================

chamados = []

with open("dados/chamados.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    for chamado in leitor:
        chamados.append(chamado)

print("Total de chamados:", len(chamados))

# ==========================================
# 2. ANALISE DOS STATUS COM PYTHON
# ==========================================

resolvidos = 0
pendentes = 0
em_andamento = 0

for chamado in chamados:
    if chamado["status"] == "Resolvido":
        resolvidos += 1
    elif chamado["status"] == "Pendente":
        pendentes += 1
    elif chamado["status"] == "Em andamento":
        em_andamento += 1

print("\n--- ANALISE DOS CHAMADOS ---")
print("Resolvidos:", resolvidos)
print("Pendentes:", pendentes)
print("Em andamento:", em_andamento)

# ==========================================
# 3. CONEXAO COM POSTGRESQL
# ==========================================

try:
    conexao = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

    print("\nConexao com PostgreSQL realizada!")

    cursor = conexao.cursor()

    # ==========================================
    # 4. IMPORTACAO DOS CHAMADOS
    # ==========================================

    with open("dados/chamados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for chamado in leitor:
            cursor.execute("""
                INSERT INTO chamados (
                    id,
                    data_abertura,
                    categoria,
                    prioridade,
                    status,
                    tempo_resolucao_horas,
                    tecnico
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """, (
                int(chamado["id"]),
                date.fromisoformat(chamado["data_abertura"]),
                chamado["categoria"],
                chamado["prioridade"],
                chamado["status"],
                float(chamado["tempo_resolucao_horas"])
                if chamado["tempo_resolucao_horas"] else None,
                chamado["tecnico"]
            ))

    conexao.commit()

    print("Chamados importados para o PostgreSQL!")

    # ==========================================
    # 5. ANALISE POR CATEGORIA
    # ==========================================

    cursor.execute("""
        SELECT categoria, COUNT(*)
        FROM chamados
        GROUP BY categoria
        ORDER BY categoria;
    """)

    categorias = cursor.fetchall()

    print("\n--- CHAMADOS POR CATEGORIA ---")

    for categoria, total in categorias:
        print(f"{categoria}: {total}")

    # ==========================================
    # 6. ANALISE POR STATUS
    # ==========================================

    cursor.execute("""
        SELECT
            status,
            COUNT(*),
            ROUND(
                COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
                2
            )
        FROM chamados
        GROUP BY status
        ORDER BY COUNT(*) DESC;
    """)

    status_resultados = cursor.fetchall()

    print("\n--- CHAMADOS POR STATUS ---")

    for status, total, percentual in status_resultados:
        print(f"{status}: {total} ({percentual}%)")

    # ==========================================
    # 7. DESEMPENHO DOS TECNICOS
    # ==========================================

    cursor.execute("""
        SELECT
            tecnico,
            COUNT(*),
            ROUND(AVG(tempo_resolucao_horas), 2)
        FROM chamados
        WHERE status = 'Resolvido'
        GROUP BY tecnico
        ORDER BY COUNT(*) DESC;
    """)

    tecnicos = cursor.fetchall()

    print("\n--- DESEMPENHO DOS TECNICOS ---")

    for tecnico, total, media in tecnicos:
        print(
            f"{tecnico}: {total} chamados resolvidos | "
            f"Tempo medio: {media} horas"
        )

    # ==========================================
    # 8. CHAMADOS NAO RESOLVIDOS
    # ==========================================

    cursor.execute("""
        SELECT
            id,
            categoria,
            prioridade,
            status,
            tecnico
        FROM chamados
        WHERE status != 'Resolvido'
        ORDER BY
            CASE prioridade
                WHEN 'Alta' THEN 1
                WHEN 'Media' THEN 2
                WHEN 'Baixa' THEN 3
                ELSE 4
            END,
            id;
    """)

    nao_resolvidos = cursor.fetchall()

    print("\n--- CHAMADOS NAO RESOLVIDOS ---")

    for id_chamado, categoria, prioridade, status, tecnico in nao_resolvidos:
        print(
            f"Chamado {id_chamado} | {categoria} | "
            f"{prioridade} | {status} | Tecnico: {tecnico}"
        )

    # ==========================================
    # 9. ALERTAS DE PRIORIDADE ALTA
    # ==========================================

    cursor.execute("""
        SELECT id, categoria, status, tecnico
        FROM chamados
        WHERE prioridade = 'Alta'
        AND status != 'Resolvido';
    """)

    alertas = cursor.fetchall()

    print("\n--- ALERTAS DE PRIORIDADE ALTA ---")

    if alertas:
        for id_chamado, categoria, status, tecnico in alertas:
            print(
                f"ATENCAO! Chamado {id_chamado} | "
                f"{categoria} | {status} | Tecnico: {tecnico}"
            )
    else:
        print("Nenhum chamado de prioridade alta pendente.")

    # ==========================================
    # 10. GERACAO DO RELATORIO TXT
    # ==========================================

    os.makedirs("relatorios", exist_ok=True)

    with open(
        "relatorios/relatorio_chamados.txt",
        "w",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write("=" * 55 + "\n")
        arquivo.write("RELATORIO DE CHAMADOS - SUPORTE TECNICO\n")
        arquivo.write("=" * 55 + "\n\n")

        arquivo.write("Projeto: Analise de Chamados de Suporte\n")
        arquivo.write("Banco de dados: PostgreSQL\n")
        arquivo.write("Linguagem: Python\n")
        arquivo.write(
            "Data de geracao: "
            + datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            + "\n\n"
        )

        # RESUMO GERAL

        cursor.execute("""
            SELECT
                COUNT(*),
                COUNT(*) FILTER (WHERE status = 'Resolvido'),
                COUNT(*) FILTER (WHERE status = 'Pendente'),
                COUNT(*) FILTER (WHERE status = 'Em andamento')
            FROM chamados;
        """)

        total, resolvidos_db, pendentes_db, andamento_db = cursor.fetchone()

        arquivo.write("1. RESUMO GERAL\n")
        arquivo.write("-" * 55 + "\n")
        arquivo.write(f"Total de chamados: {total}\n")
        arquivo.write(f"Resolvidos: {resolvidos_db}\n")
        arquivo.write(f"Pendentes: {pendentes_db}\n")
        arquivo.write(f"Em andamento: {andamento_db}\n")

        if total > 0:
            taxa = resolvidos_db * 100 / total
            arquivo.write(f"Taxa geral de resolucao: {taxa:.2f}%\n")

        # CATEGORIAS

        arquivo.write("\n2. CHAMADOS POR CATEGORIA\n")
        arquivo.write("-" * 55 + "\n")

        for categoria, quantidade in categorias:
            arquivo.write(f"{categoria}: {quantidade} chamados\n")

        # STATUS

        arquivo.write("\n3. DISTRIBUICAO POR STATUS\n")
        arquivo.write("-" * 55 + "\n")

        for status, quantidade, percentual in status_resultados:
            arquivo.write(
                f"{status}: {quantidade} ({percentual}%)\n"
            )

        # DESEMPENHO DOS TECNICOS

        arquivo.write("\n4. DESEMPENHO DOS TECNICOS\n")
        arquivo.write("-" * 55 + "\n")

        for tecnico, quantidade, media in tecnicos:
            arquivo.write(
                f"{tecnico}: {quantidade} resolvidos | "
                f"Media de resolucao: {media} horas\n"
            )

        # CHAMADOS NAO RESOLVIDOS

        arquivo.write("\n5. CHAMADOS NAO RESOLVIDOS\n")
        arquivo.write("-" * 55 + "\n")

        if nao_resolvidos:
            for id_chamado, categoria, prioridade, status, tecnico in nao_resolvidos:
                arquivo.write(
                    f"Chamado {id_chamado} | {categoria} | "
                    f"{prioridade} | {status} | Tecnico: {tecnico}\n"
                )
        else:
            arquivo.write("Nenhum chamado pendente.\n")

        # ALERTAS

        arquivo.write("\n6. ALERTAS DE PRIORIDADE ALTA\n")
        arquivo.write("-" * 55 + "\n")

        if alertas:
            for id_chamado, categoria, status, tecnico in alertas:
                arquivo.write(
                    f"ATENCAO! Chamado {id_chamado} | "
                    f"{categoria} | {status} | Tecnico: {tecnico}\n"
                )
        else:
            arquivo.write("Nenhum alerta de prioridade alta.\n")

        arquivo.write("\n" + "=" * 55 + "\n")
        arquivo.write("FIM DO RELATORIO\n")
        arquivo.write("=" * 55 + "\n")

    print("\nRelatorio TXT gerado com sucesso!")
    print("Local: relatorios/relatorio_chamados.txt")

    # ==========================================
    # 11. ENCERRAMENTO DA CONEXAO
    # ==========================================

    cursor.close()
    conexao.close()

except Exception as erro:
    print("Erro:", erro)
