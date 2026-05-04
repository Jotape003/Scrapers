import sqlite3

DB_NAME = "holidu_data.db"

def init_db():
    ''' Cria a tabela de imóveis '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS imoveis (
            id TEXT PRIMARY KEY,
            titulo TEXT,
            preco REAL,
            link TEXT,
            data_checkin TEXT,
            data_checkout TEXT,
            data_extracao DATETIME,
            ferramenta_origem TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save(dados):
    ''' Salva ou atualiza um imóvel '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    sql = '''
        INSERT INTO imoveis (id, titulo, preco, link, data_checkin, data_checkout, data_extracao, ferramenta_origem)
        VALUES (:id, :titulo, :preco, :link, :checkin, :checkout, :agora, :tool)
        ON CONFLICT(id) DO UPDATE SET
            preco=excluded.preco,
            data_extracao=excluded.data_extracao,
            ferramenta_origem=excluded.ferramenta_origem
    '''
    
    try:
        cursor.execute(sql, dados)
        conn.commit()
    except Exception as e:
        print(f"Erro ao salvar {dados['id']}: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print("Banco de dados inicializado com sucesso!")