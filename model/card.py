from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime, timedelta
from typing import Union

from model import Base


class Card(Base):
    __tablename__ = 'tb_cards'

    card_id = Column("pk_card", Integer, primary_key=True)
    card_front = Column(String(500))
    card_back = Column(String(500))
    card_interval = Column(Integer, default=1)
    date_revision = Column(DateTime)
    qtd_response = Column(Integer, default=0)
    data_insercao = Column(DateTime, default=datetime.now())

    def __init__(self, card_front: str, card_back: str,
                 date_revision: Union[DateTime, None] = None):
        """
        Cria um Card

        Arguments:
            card_front: frente do cartão (pergunta)
            card_back: verso do cartão (resposta)
            date_revision: data de revisão (padrão: amanhã)
        """
        self.card_front = card_front
        self.card_back = card_back
        self.card_interval = 1
        self.qtd_response = 0

        # se não for informada, será amanhã
        if date_revision:
            self.date_revision = date_revision
        else:
            self.date_revision = datetime.now() + timedelta(days=1)

    def update_revision_date(self, acertou: bool):
        """
        Atualiza a data de revisão baseado na resposta
        """
        print(f"UPDATE_REVISION_DATE - Card {self.card_id}: acertou={acertou}, qtd_response_antes={self.qtd_response}")

        # Sempre incrementa a quantidade de respostas
        self.qtd_response += 1

        if acertou:
            # Se acertou, usa a progressão normal de intervalos
            if self.qtd_response == 1:
                days = 5
            elif self.qtd_response == 2:
                days = 7
            elif self.qtd_response == 3:
                days = 30
            elif self.qtd_response == 4:
                days = 120
            else:  # 5 ou mais
                days = 360

            self.card_interval = days
            self.date_revision = datetime.now() + timedelta(days=days)
            print(f"ACERTOU - Card {self.card_id}: qtd_response_depois={self.qtd_response}, days={days}")
        else:
            # Se errou, próxima revisão é amanhã 
            self.date_revision = datetime.now() + timedelta(days=1)
            self.card_interval = 1
            print(f"ERROU - Card {self.card_id}: qtd_response_depois={self.qtd_response}, próxima_revisão=amanhã")