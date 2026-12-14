CensoEscolarData

Link para o repositório do projeto:https://github.com/ErickSantos2000/CensoEscolarData/tree/sqlalchemy

## Requisições no Insomnia

Importe o arquivo `insomnia/CensoEscolarAPI.json` no Insomnia usando **Import/Export → Import Data → From File**.

As requisições usam URLs completas com `http://127.0.0.1:5000` e valores literais nos caminhos, sem variáveis de ambiente na URL. As rotas por ID usam valores de exemplo (`1` e código de entidade `123456789`); altere esses segmentos diretamente na URL para corresponder aos registros do seu banco. Se a API estiver em outro host ou porta, edite o endereço nas próprias requisições.

A coleção contém todas as rotas atualmente registradas na API: raiz, health check, CRUD de instituições e rotas de cursos. Os endpoints de indicadores (RF03) e resumo municipal (RF04) ainda não estão implementados e, por isso, não fazem parte da coleção.

