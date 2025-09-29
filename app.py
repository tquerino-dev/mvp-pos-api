from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote
from datetime import datetime, date

from sqlalchemy.exc import IntegrityError

from model import Session, Card
from logger import logger
from schemas import *
from flask_cors import CORS

info = Info(title="FlashCards-MVP API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
card_tag = Tag(name="Card", description="Adição, visualização e remoção de cards à base")
estudo_tag = Tag(name="Estudo", description="Funcionalidades para estudar com os cards")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/card', tags=[card_tag],
          responses={"200": CardViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_card(form: CardSchema):
    """Adiciona um novo Card à base de dados

    Retorna uma representação do card criado.
    """
    card = Card(
        card_front=form.card_front,
        card_back=form.card_back)
    logger.debug(f"Adicionando card: '{card.card_front}'")
    # criando conexão com a base
    session = Session()
    try:
        # adicionando card
        session.add(card)
        # efetivando o comando de adição de novo item na tabela
        session.commit()
        logger.debug(f"Adicionado card: '{card.card_front}'")
        return apresenta_card(card), 200

    except IntegrityError as e:
        # caso haja algum erro de integridade
        error_msg = "Erro de integridade nos dados :/"
        logger.warning(f"Erro ao adicionar card '{card.card_front}', {error_msg}")
        return {"mesage": error_msg}, 409

    except Exception as e:
        # caso um erro fora do previsto
        error_msg = "Não foi possível salvar novo card :/"
        logger.warning(f"Erro ao adicionar card '{card.card_front}', {error_msg}")
        return {"mesage": error_msg}, 400
    finally:
        session.close()


@app.get('/cards', tags=[card_tag],
         responses={"200": ListagemCardsSchema, "404": ErrorSchema})
def get_cards():
    """Faz a busca por todos os Cards cadastrados

    Retorna uma representação da listagem de cards.
    """
    logger.debug(f"Coletando cards ")
    # criando conexão com a base
    session = Session()
    try:
        # fazendo a busca
        cards = session.query(Card).all()

        if not cards:
            # se não há cards cadastrados
            return {"cards": []}, 200
        else:
            logger.debug(f"%d cards encontrados" % len(cards))
            # retorna a representação de cards
            return apresenta_cards(cards), 200
    finally:
        session.close()


@app.get('/card', tags=[card_tag],
         responses={"200": CardViewSchema, "404": ErrorSchema})
def get_card(query: CardBuscaSchema):
    """Faz a busca por um Card a partir do id do card

    Retorna uma representação do card encontrado.
    """
    card_id = query.card_id
    logger.debug(f"Coletando dados sobre card #{card_id}")
    # criando conexão com a base
    session = Session()
    try:
        # fazendo a busca
        card = session.query(Card).filter(Card.card_id == card_id).first()

        if not card:
            # se o card não foi encontrado
            error_msg = "Card não encontrado na base :/"
            logger.warning(f"Erro ao buscar card '{card_id}', {error_msg}")
            return {"mesage": error_msg}, 404
        else:
            logger.debug(f"Card encontrado: '{card.card_front}'")
            # retorna a representação de card
            return apresenta_card(card), 200
    finally:
        session.close()


@app.delete('/card', tags=[card_tag],
            responses={"200": CardDelSchema, "404": ErrorSchema})
def del_card(query: CardBuscaSchema):
    """Deleta um Card a partir do id do card informado

    Retorna uma mensagem de confirmação da remoção.
    """
    card_id = query.card_id
    logger.debug(f"Deletando dados sobre card #{card_id}")
    # criando conexão com a base
    session = Session()
    try:
        # fazendo a remoção
        count = session.query(Card).filter(Card.card_id == card_id).delete()
        session.commit()

        if count:
            # retorna a representação da mensagem de confirmação
            logger.debug(f"Deletado card #{card_id}")
            return {"mesage": "Card removido", "card_id": card_id}
        else:
            # se o card não foi encontrado
            error_msg = "Card não encontrado na base :/"
            logger.warning(f"Erro ao deletar card #'{card_id}', {error_msg}")
            return {"mesage": error_msg}, 404
    finally:
        session.close()


@app.get('/cards/estudo', tags=[estudo_tag],
         responses={"200": ListagemCardsSchema, "404": ErrorSchema})
def get_cards_estudo():
    """Faz a busca por Cards que precisam ser revisados hoje

    Retorna uma representação da listagem de cards para estudo.
    """
    logger.debug(f"Coletando cards para estudo de hoje")
    # criando conexão com a base
    session = Session()
    try:
        # fazendo a busca por cards que precisam ser revisados hoje ou antes
        hoje = datetime.now()
        cards = session.query(Card).filter(Card.date_revision <= hoje).all()

        if not cards:
            # se não há cards para estudar hoje
            return {"cards": []}, 200
        else:
            logger.debug(f"%d cards para estudar hoje" % len(cards))
            # retorna a representação de cards para estudo
            return apresenta_cards_estudo(cards), 200
    finally:
        session.close()


@app.get('/card/estudo', tags=[estudo_tag],
         responses={"200": CardViewSchema, "404": ErrorSchema})
def get_card_estudo(query: CardBuscaSchema):
    """Faz a busca por um Card para estudo (retorna frente e verso)

    Retorna uma representação completa do card para estudo.
    """
    card_id = query.card_id
    logger.debug(f"Coletando card completo para estudo #{card_id}")
    # criando conexão com a base
    session = Session()
    try:
        # fazendo a busca
        card = session.query(Card).filter(Card.card_id == card_id).first()

        if not card:
            # se o card não foi encontrado
            error_msg = "Card não encontrado na base :/"
            logger.warning(f"Erro ao buscar card '{card_id}', {error_msg}")
            return {"mesage": error_msg}, 404
        else:
            logger.debug(f"Card encontrado para estudo: '{card.card_front}'")
            # retorna a representação completa do card
            return apresenta_card_completo_estudo(card), 200
    finally:
        session.close()


@app.post('/card/resposta', tags=[estudo_tag],
          responses={"200": CardViewSchema, "404": ErrorSchema})
def responder_card(form: CardResponseSchema):
    """Processa a resposta de um card e atualiza sua data de revisão

    Retorna uma representação do card atualizado.
    """
    card_id = form.card_id
    acertou = form.acertou
    logger.info(f"INICIANDO RESPOSTA - Card ID: {card_id}, Acertou: {acertou}")

    # criando conexão com a base
    session = Session()
    try:
        # fazendo a busca pelo card
        card = session.query(Card).filter(Card.card_id == card_id).first()

        if not card:
            # se card não encontrado
            error_msg = "Card não encontrado na base :/"
            logger.warning(f"Erro ao processar resposta do card '{card_id}', {error_msg}")
            return {"mesage": error_msg}, 404

        logger.info(f"ANTES - Card {card_id}: qtd_response={card.qtd_response}, interval={card.card_interval}")

        # atualizando a data de revisão baseado na resposta
        card.update_revision_date(acertou)
        session.commit()

        logger.info(f"DEPOIS - Card {card_id}: qtd_response={card.qtd_response}, interval={card.card_interval}")
        logger.info(f"FINALIZADO - Resposta processada para card #{card_id}")

        # retorna a representação do card
        return apresenta_card(card), 200
    finally:
        session.close()


if __name__ == '__main__':
    app.run(debug=True)