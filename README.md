# Pipeline Olist — Python, PostgreSQL e análise de dados

Projeto didático desenvolvido a partir do conjunto público Brazilian E-Commerce
Public Dataset by Olist, obtido pelo KaggleHub. O pipeline conecta obtenção,
diagnóstico, tratamento, carga e análise. Ele usa quatro arquivos da fonte,
sem alterar seus conteúdos originais.

## Fonte e escopo

- Fonte: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Identificador: olistbr/brazilian-ecommerce.
- Arquivos: customers, orders, order_items e order_payments.
- Confira a versão obtida, a descrição e os termos na página da fonte.
- Este projeto não inclui tabelas de produtos, vendedores, avaliações ou geolocalização.
- Registre o período efetivamente encontrado e a data da sua execução.
- Trata-se de um conjunto histórico; os resultados não descrevem a operação atual.

## Modelo e camadas

Raw preserva os campos dos CSVs como texto. Silver aplica tipos, regras, PK e FK.
Gold oferece uma VIEW por pedido e uma tabela por mês de compra e UF.

- customers: cadastro identificado por customer_id; PK customer_id.
- orders: pedido; PK order_id; FK customer_id.
- order_items: item sequenciado do pedido; PK (order_id, order_item_id).
- payments: registro de pagamento; PK (order_id, payment_sequential).
- Itens e pagamentos referenciam orders por order_id.
- customer_unique_id permite reconhecer uma pessoa em compras diferentes.
- payment_installments informa o parcelamento; não multiplica payment_value.

## Executar no Google Colab

Abra o notebook, salve uma cópia e execute A01 a A12; depois B01 a B13;
por fim C01 a C15. A13 e B14 demonstram restrições e rollback.
A04 grava e executa a obtenção pelo Kaggle.
Uma sessão nova exige reconstruir o servidor e as camadas.
O endereço 127.0.0.1 é o ambiente do Colab, não o computador do aluno.
Salve separadamente o notebook em notebooks/ ao organizar sua entrega.

## Executar fora do Colab

1. Instale Python e PostgreSQL e crie um ambiente virtual Python.
2. Execute python -m pip install -r requirements.txt.
3. Copie .env.example para .env e preencha os parâmetros locais.
4. Se aula_olist ainda não existir, execute sql/00_criar_banco.sql conectado
   ao banco postgres e com autocommit.
5. Conecte-se a aula_olist e execute sql/01_modelo.sql.
6. Execute python src/01_obter_dados.py --fonte kaggle.
7. Execute python src/02_extrair.py.
8. Execute python src/03_transformar.py.
9. Execute python src/04_atualizar_gold.py.
10. Execute python src/05_analisar.py.

Execute os comandos Python na pasta principal do projeto.
Se o Kaggle solicitar autenticação ou aceite, utilize o mecanismo oficial.

## Reexecução e qualidade

As cargas Raw e Silver substituem explicitamente suas quatro tabelas dentro
de uma transação; inserem clientes, pedidos e depois as tabelas filhas.
Falhas na transação desfazem a carga. Não há carga incremental neste projeto.
Depois de alterar a Silver, recalcule a tabela Gold.

Consulte relatorios/perfil_raw.csv e relatorios/qualidade_silver.csv.
Para cada tabela, entrada deve ser igual a válidos mais separados.
Os registros separados ficam em data/rejeitados, com motivos.
Zero rejeitados é um resultado possível e não significa ausência de
limitações analíticas. Datas opcionais ausentes continuam ausentes.
As funções não inventam valores monetários nem eventos.

## Indicadores

- Comercial por UF e mês: pedidos delivered com itens válidos.
- Valor dos itens: soma dos preços, sem frete; não é lucro.
- Ticket com frete: soma dos valores dos pedidos dividida pela quantidade.
- Pagamentos: total por pedido antes do JOIN; categorias exclusivas.
- Status: todos os pedidos válidos.
- Atraso: somente delivered com datas disponíveis; dias de calendário.
- Conciliação: pedidos com itens e pagamentos, de qualquer status,
  cuja diferença absoluta ultrapassa R$ 0,01.

Os seis CSVs e três gráficos em relatorios documentam a execução.
Escreva conclusões com números obtidos, população, denominador e limitações.
Não some pessoas distintas de vários grupos para obter pessoas únicas globais.
Não trate divergência como causa comprovada nem ausência como zero.

## Entrega

Complete autoria, perguntas de negócio, decisões e interpretações.
Não publique .env, senhas ou tokens. O .env.example contém apenas um modelo.
data/ está no .gitignore. O script de obtenção permite buscar novamente a fonte.
O ZIP não inclui os CSVs de origem nem uma cópia pronta do banco.
