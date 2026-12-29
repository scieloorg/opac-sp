# Migração do MongoDB 3.6 para 8.0

Esta versão da aplicação usa Python 3.11, MongoEngine 0.29 e PyMongo 4.20 e é
validada com MongoDB 8.0.

## Atenção

Não reutilize o diretório de dados do MongoDB 3.6 (nem um volume já aberto pelo
MongoDB 9) em um servidor 8.0. Preserve a origem e faça uma migração lógica
para uma instância MongoDB 8.0 nova.

## Roteiro recomendado

1. Coloque a aplicação antiga em modo somente leitura e faça um backup completo
   do MongoDB 3.6 com uma versão do `mongodump` compatível com a origem.
2. Suba uma instância MongoDB 8.0 vazia, em um volume novo.
3. Restaure o arquivo com `mongorestore --archive=<arquivo> --gzip`.
4. Compare, por coleção, a quantidade de documentos e os índices entre origem e
   destino. Recrie usuários e papéis quando não estiverem incluídos no backup.
5. Execute a aplicação e valide página inicial, periódico, fascículo, artigo,
   painel administrativo, workers e tarefas agendadas.
6. Mantenha a origem 3.6 intacta até concluir a homologação.

Os arquivos `docker-compose*.yml` usam o volume nomeado `opac-mongo8-data` em
`/data/db`, separado de volumes de outras versões do MongoDB.

## Replica set de produção

Com Docker Compose 2.24 ou superior, webapp, worker e scheduler carregam
opcionalmente a configuração de `.env.mongo-rs.local`. Para acessar um
replica set externo, defina neste arquivo a URI e o nome do banco:

```dotenv
OPAC_MONGODB_URI=mongodb://mongo1.example.org:27017,mongo2.example.org:27017,mongo3.example.org:27017/opac?replicaSet=rs0&authSource=admin
OPAC_MONGODB_NAME=opac
```

Se a autenticação for exigida, defina também `OPAC_MONGODB_USER` e
`OPAC_MONGODB_PASS` no mesmo arquivo, que deve ter permissão `600` e está
ignorado pelo Git. Para usar o MongoDB local, deixe a URI ausente e ative
o profile `local-mongo`:

```bash
docker compose -f docker-compose-dev.yml --profile local-mongo up -d
```
