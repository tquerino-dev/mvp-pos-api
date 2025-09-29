# FlashCards-MVP API

Este projeto faz se trata de um sistema de Flash Cards, no qual, o usuário tem a possibilidade de cadastrar perguntas e respostas, que automaticamente entrarão em um ciclo de repetição espaçada, auxiliando na memorização e fixação do conteúdo.


## Funçoes da primeira versão

- A primeira versão será implementada com um cadastro de cards, cada card conterá  uma pergunta e uma resposta;
- Quando eu cadastrar o card, ele entrará em uma rotina de revisão espaçada que seguirá o seguinte critério:
	- Após o cadastro, o card será exibido pela primeira vez após 24 horas;
	- Quando o card for exibido, caso eu acerte, ele será exibido novamente 5,  7, 30, 120, 365;
    - Em caso de erro ele é repetido em 24 horas e volta para o ciclo em caso de acerto.


## Como executar

Será necessário ter todas as libs python listadas no `requirements.txt` instaladas.
Após clonar o repositório, é necessário ir ao diretório raiz, pelo terminal, para poder executar os comandos descritos abaixo.

> É fortemente indicado o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html).

```
(env)$ pip install -r requirements.txt
```

Este comando instala as dependências/bibliotecas, descritas no arquivo `requirements.txt`.

Para executar a API basta executar:

```
(env)$ flask run --host 0.0.0.0 --port 5002
```

Em modo de desenvolvimento é recomendado executar utilizando o parâmetro reload, que reiniciará o servidor
automaticamente após uma mudança no código fonte.

```
(env)$ flask run --host 0.0.0.0 --port 5002 --reload
```

Abra o [http://localhost:5002/#/](http://localhost:5002/#/) no navegador para verificar o status da API em execução.