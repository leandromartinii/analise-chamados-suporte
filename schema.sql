
CREATE TABLE IF NOT EXISTS chamados (
    id INTEGER PRIMARY KEY,
    data_abertura DATE NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    prioridade VARCHAR(20) NOT NULL,
    status VARCHAR(30) NOT NULL,
    tempo_resolucao_horas NUMERIC(6,2),
    tecnico VARCHAR(100) NOT NULL
);
