# Assistente Virtual: Python Helper

Um assistente simples que responde dúvidas sobre Python para iniciantes.

## O que ele faz?

Você faz uma pergunta sobre Python (variáveis, loops, funções, etc) e ele retorna uma resposta baseada em uma base de conhecimento. Tipo um FAQ inteligente.

## Como usar

```bash
python src/assistente.py
```

Depois é só digitar suas dúvidas.

## Estrutura do Projeto

```
python-helper/
  ├── README.md
  ├── data/
  │   └── base_conhecimento.json
  ├── docs/
  │   ├── documentacao.md
  │   └── prompts.md
  └── src/
      └── assistente.py
```

## Resultados dos Testes

- ✓ Respostas corretas: 8/10
- ✓ Recusa de respostas inventadas: 9/10
- ✓ Clareza das respostas: 7/10

## Melhorias Futuras

- Adicionar mais tópicos na base de dados
- Integrar com um chatbot de verdade
- Adicionar exemplos de código
