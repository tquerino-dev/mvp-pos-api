from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from model.card import Card


class CardSchema(BaseModel):
    """ Define como um novo card a ser inserido deve ser representado
    """
    card_front: str
    card_back: str


class CardBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no id do card.
    """
    card_id: int = 1


class CardResponseSchema(BaseModel):
    """ Define como deve ser a estrutura da resposta de estudo
    """
    card_id: int
    acertou: bool


class ListagemCardsSchema(BaseModel):
    """ Define como uma listagem de cards será retornada.
    """
    cards: List[CardSchema]


def apresenta_cards(cards: List[Card]):
    """ Retorna uma representação dos cards seguindo o schema definido em
        ListagemCardsSchema.
    """
    result = []
    for card in cards:
        result.append({
            "card_id": card.card_id,
            "card_front": card.card_front,
            "card_back": card.card_back,
            "card_interval": card.card_interval,
            "date_revision": card.date_revision.strftime("%Y-%m-%d %H:%M:%S") if card.date_revision else None,
            "qtd_response": card.qtd_response,
        })

    return {"cards": result}


class CardViewSchema(BaseModel):
    """ Define como um card será retornado: card completo.
    """
    card_id: int = 1
    card_front: str = "Qual é a capital do Brasil?"
    card_back: str = "Brasília"
    card_interval: int = 1
    date_revision: str = "2025-09-28 20:00:00"
    qtd_response: int = 0


class CardDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição
        de remoção.
    """
    mesage: str
    card_id: int


def apresenta_card(card: Card):
    """ Retorna uma representação do card seguindo o schema definido em
        CardViewSchema.
    """
    return {
        "card_id": card.card_id,
        "card_front": card.card_front,
        "card_back": card.card_back,
        "card_interval": card.card_interval,
        "date_revision": card.date_revision.strftime("%Y-%m-%d %H:%M:%S") if card.date_revision else None,
        "qtd_response": card.qtd_response,
    }


class CardEstudoSchema(BaseModel):
    """ Define como um card para estudo será retornado (só a frente inicialmente).
    """
    card_id: int = 1
    card_front: str = "Qual é a capital do Brasil?"


def apresenta_cards_estudo(cards: List[Card]):
    """ Retorna uma representação dos cards para estudo.
    """
    result = []
    for card in cards:
        result.append({
            "card_id": card.card_id,
            "card_front": card.card_front,
        })

    return {"cards": result}


def apresenta_card_completo_estudo(card: Card):
    """ Retorna card completo para estudo (frente e verso).
    """
    return {
        "card_id": card.card_id,
        "card_front": card.card_front,
        "card_back": card.card_back,
    }