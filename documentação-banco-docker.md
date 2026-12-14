# Banco de Dados `postgres20262` (Docker)

## 1. Criar e subir o banco

```bash
docker run --name postgres20262 \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=123456 \
  -e POSTGRES_DB=censoescolar \
  -p 5435:5432 \
  -d postgres:18.6-alpine3.24
```

* **Host:** `localhost`
* **Porta:** `5435`
* **Banco:** `censoescolar`
* **Usuário:** `postgres`
* **Senha:** `123456`

---

## 2. Apagar o banco (container)

```bash
docker stop postgres20262
docker rm postgres20262
```

Se quiser limpar volumes não usados depois:

```bash
docker volume prune
```

---

## 3. Entrar no `psql` e listar tabelas

Entrar no terminal interativo do `psql`:

```bash
docker exec -it postgres20262 psql -U postgres -d censoescolar
```

Listar tabelas dentro do `psql`:

```sql
\dt
```

Listar tabelas direto pelo terminal sem entrar no modo interativo:

```bash
docker exec -it postgres20262 psql -U postgres -d censoescolar -c "\dt"
```

---

## 4. Comandos básicos do dia a dia

### Docker

| Comando | O que faz |
| :--- | :--- |
| `docker ps` | Lista containers em execução |
| `docker ps -a` | Lista todos os containers (ativos e parados) |
| `docker start postgres20262` | Inicia o container parado |
| `docker stop postgres20262` | Para o container |
| `docker restart postgres20262` | Reinicia o container |
| `docker logs -f postgres20262` | Acompanha os logs do container em tempo real |
| `docker volume ls` | Lista os volumes existentes |

### PostgreSQL (`psql`)

| Comando | O que faz |
| :--- | :--- |
| `\dt` | Lista as tabelas do schema atual (`public`) |
| `\dt+` | Lista as tabelas com detalhes (tamanho, descrição) |
| `\d nome_da_tabela` | Mostra colunas, tipos e chaves de uma tabela |
| `\l` | Lista os bancos de dados |
| `\du` | Lista os usuários/roles |
| `\conninfo` | Mostra informações da conexão atual |
| `\q` | Sai do `psql` |